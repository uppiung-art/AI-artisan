#!/usr/bin/env python3
"""
파일 시간대별 정리 스크립트
- 지정된 폴더 내 파일들을 수정 시간 기준으로 그룹화
- Git 커밋 이력 기반 시간 정리 지원
- 시간대별 폴더를 생성하고 파일을 복사하는 기능
"""

import os
import subprocess
import shutil
import argparse
from datetime import datetime
from collections import defaultdict


def get_files_with_times(target_dir):
    """대상 디렉토리 내 모든 파일의 수정 시간을 수집"""
    file_times = []
    for root, dirs, files in os.walk(target_dir):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != 'node_modules']
        for f in files:
            if f.startswith('.'):
                continue
            filepath = os.path.join(root, f)
            mtime = os.path.getmtime(filepath)
            mod_time = datetime.fromtimestamp(mtime)
            rel_path = os.path.relpath(filepath, target_dir)
            file_times.append((rel_path, filepath, mod_time, os.path.getsize(filepath)))
    return file_times


def get_files_with_git_times(target_dir):
    """Git 커밋 이력에서 파일의 마지막 수정 시간을 가져옴"""
    repo_root = target_dir
    # git repo root 찾기
    try:
        result = subprocess.run(
            ['git', 'rev-parse', '--show-toplevel'],
            capture_output=True, text=True, cwd=target_dir
        )
        if result.returncode == 0:
            repo_root = result.stdout.strip()
    except FileNotFoundError:
        pass

    file_times = []
    for root, dirs, files in os.walk(target_dir):
        dirs[:] = [d for d in dirs if not d.startswith('.') and d != 'node_modules']
        for f in files:
            if f.startswith('.'):
                continue
            filepath = os.path.join(root, f)
            rel_to_repo = os.path.relpath(filepath, repo_root)
            rel_path = os.path.relpath(filepath, target_dir)

            # git log로 마지막 커밋 시간 가져오기
            try:
                result = subprocess.run(
                    ['git', 'log', '-1', '--format=%aI', '--', rel_to_repo],
                    capture_output=True, text=True, cwd=repo_root
                )
                if result.returncode == 0 and result.stdout.strip():
                    time_str = result.stdout.strip()
                    mod_time = datetime.fromisoformat(time_str)
                else:
                    mod_time = datetime.fromtimestamp(os.path.getmtime(filepath))
            except (FileNotFoundError, ValueError):
                mod_time = datetime.fromtimestamp(os.path.getmtime(filepath))

            file_times.append((rel_path, filepath, mod_time, os.path.getsize(filepath)))
    return file_times


def group_by_time(file_times, granularity='hour'):
    """시간 단위로 파일을 그룹화"""
    groups = defaultdict(list)
    for rel_path, filepath, mod_time, size in file_times:
        if granularity == 'year':
            key = mod_time.strftime('%Y')
        elif granularity == 'month':
            key = mod_time.strftime('%Y-%m')
        elif granularity == 'day':
            key = mod_time.strftime('%Y-%m-%d')
        elif granularity == 'hour':
            key = mod_time.strftime('%Y-%m-%d_%Hh')
        elif granularity == 'minute':
            key = mod_time.strftime('%Y-%m-%d_%H%M')
        else:
            key = mod_time.strftime('%Y-%m-%d_%Hh')
        groups[key].append((rel_path, filepath, mod_time, size))
    return groups


def format_size(size_bytes):
    """파일 크기를 사람이 읽기 좋은 형식으로 변환"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024:
            return f"{size_bytes:.1f}{unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f}TB"


def get_file_type(filename):
    """파일 확장자에 따라 카테고리 반환"""
    ext = os.path.splitext(filename)[1].lower()
    categories = {
        '.tsx': 'React 컴포넌트',
        '.ts': 'TypeScript',
        '.js': 'JavaScript',
        '.mjs': 'ES Module',
        '.jsx': 'React JSX',
        '.css': '스타일시트',
        '.json': '데이터/설정',
        '.svg': 'SVG 이미지',
        '.ico': '아이콘',
        '.md': '문서',
        '.png': '이미지',
        '.jpg': '이미지',
        '.gif': '이미지',
    }
    return categories.get(ext, '기타')


def print_report(groups, source_label='파일시스템'):
    """시간대별 파일 목록 리포트 출력"""
    print("=" * 70)
    print(f"  파일 시간대별 정리 결과 (기준: {source_label})")
    print("=" * 70)

    total_files = 0
    total_size = 0

    for time_key in sorted(groups.keys()):
        files = groups[time_key]
        group_size = sum(s for _, _, _, s in files)
        total_files += len(files)
        total_size += group_size

        print(f"\n  [{time_key}] - {len(files)}개 파일 ({format_size(group_size)})")
        print("  " + "-" * 55)

        # 파일 카테고리별로 그룹 표시
        by_category = defaultdict(list)
        for rel_path, _, mod_time, size in files:
            cat = get_file_type(rel_path)
            by_category[cat].append((rel_path, mod_time, size))

        for cat in sorted(by_category.keys()):
            cat_files = sorted(by_category[cat], key=lambda x: x[0])
            print(f"    [{cat}]")
            for rel_path, mod_time, size in cat_files:
                time_str = mod_time.strftime('%H:%M:%S')
                print(f"      {time_str}  {format_size(size):>8s}  {rel_path}")

    print(f"\n{'=' * 70}")
    print(f"  총 {len(groups)}개 시간대 | {total_files}개 파일 | {format_size(total_size)}")
    print(f"{'=' * 70}")


def organize_files(groups, target_dir, output_dir):
    """시간대별 폴더를 생성하고 파일을 복사"""
    os.makedirs(output_dir, exist_ok=True)

    for time_key in sorted(groups.keys()):
        time_dir = os.path.join(output_dir, time_key)
        os.makedirs(time_dir, exist_ok=True)

        for rel_path, filepath, _, _ in groups[time_key]:
            dest = os.path.join(time_dir, rel_path)
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.copy2(filepath, dest)

    print(f"\n파일이 '{output_dir}' 폴더에 시간대별로 정리되었습니다.")


def main():
    parser = argparse.ArgumentParser(
        description='폴더 내 파일을 수정 시간 기준으로 시간대별 정리'
    )
    parser.add_argument(
        'target',
        nargs='?',
        default='my-portfolio',
        help='정리할 대상 폴더 경로 (기본: my-portfolio)'
    )
    parser.add_argument(
        '-g', '--granularity',
        choices=['year', 'month', 'day', 'hour', 'minute'],
        default='hour',
        help='시간 그룹화 단위 (기본: hour)'
    )
    parser.add_argument(
        '-o', '--output',
        default=None,
        help='정리된 파일을 복사할 출력 폴더 (미지정시 리포트만 출력)'
    )
    parser.add_argument(
        '--copy',
        action='store_true',
        help='파일을 시간대별 폴더로 실제 복사'
    )
    parser.add_argument(
        '--git',
        action='store_true',
        help='Git 커밋 이력 기반으로 시간 정보 사용'
    )

    args = parser.parse_args()

    target_dir = os.path.abspath(args.target)
    if not os.path.isdir(target_dir):
        print(f"오류: '{target_dir}' 폴더를 찾을 수 없습니다.")
        return 1

    print(f"대상 폴더: {target_dir}")
    print(f"그룹화 단위: {args.granularity}")
    print(f"시간 기준: {'Git 커밋 이력' if args.git else '파일시스템 수정시간'}")

    if args.git:
        file_times = get_files_with_git_times(target_dir)
        source_label = 'Git 커밋 이력'
    else:
        file_times = get_files_with_times(target_dir)
        source_label = '파일시스템 수정시간'

    if not file_times:
        print("정리할 파일이 없습니다.")
        return 0

    groups = group_by_time(file_times, args.granularity)
    print_report(groups, source_label)

    if args.copy:
        output_dir = args.output or os.path.join(
            os.path.dirname(target_dir), 'organized_by_time'
        )
        organize_files(groups, target_dir, output_dir)

    return 0


if __name__ == '__main__':
    exit(main())
