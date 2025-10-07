#!/usr/bin/env python3

import json
import os
import sys
import shutil
from pathlib import Path
from datetime import datetime, timedelta


def format_size(size_bytes):
    """Format file size in human readable format."""
    if size_bytes == 0:
        return "0 B"

    size_names = ["B", "KB", "MB", "GB", "TB"]
    i = 0
    while size_bytes >= 1024 and i < len(size_names) - 1:
        size_bytes /= 1024.0
        i += 1

    if i == 0:
        return f"{int(size_bytes)} {size_names[i]}"
    else:
        return f"{size_bytes:.2f} {size_names[i]}"


def get_directory_size(directory_path):
    """Get total size of a directory."""
    total_size = 0
    try:
        for dirpath, dirnames, filenames in os.walk(directory_path):
            for filename in filenames:
                file_path = os.path.join(dirpath, filename)
                if os.path.exists(file_path):
                    total_size += os.path.getsize(file_path)
    except (OSError, PermissionError):
        pass
    return total_size


def clean_system_cache():
    """Clean system cache."""
    print("🧹 清理系统缓存...")
    cache_path = Path.home() / 'Library' / 'Caches' / 'claude-cli-nodejs'
    if cache_path.exists():
        try:
            shutil.rmtree(cache_path)
            print(f"   ✅ 已清理: {cache_path}")
        except Exception as e:
            print(f"   ❌ 清理失败: {e}")
    else:
        print(f"   ℹ️  目录不存在: {cache_path}")


def clean_shell_snapshots():
    """Clean old shell snapshots (keep latest 10)."""
    print("🧹 清理旧的 shell 快照...")
    snapshots_dir = Path.home() / '.claude' / 'shell-snapshots'
    if snapshots_dir.exists():
        try:
            # Find all .sh files and sort by modification time (newest first)
            sh_files = list(snapshots_dir.glob('*.sh'))
            sh_files.sort(key=lambda x: x.stat().st_mtime, reverse=True)

            # Remove files beyond the latest 10
            removed_count = 0
            for old_file in sh_files[10:]:
                old_file.unlink()
                removed_count += 1

            if removed_count > 0:
                print(f"   ✅ 已清理 {removed_count} 个旧的 shell 快照")
            else:
                print(f"   ℹ️  没有需要清理的 shell 快照")
        except Exception as e:
            print(f"   ❌ 清理失败: {e}")
    else:
        print(f"   ℹ️  目录不存在: {snapshots_dir}")


def clean_old_todos():
    """Clean old todos (keep last 7 days)."""
    print("🧹 清理旧的待办事项...")
    todos_dir = Path.home() / '.claude' / 'todos'
    if todos_dir.exists():
        try:
            # Calculate cutoff date (7 days ago)
            cutoff_date = datetime.now() - timedelta(days=7)
            removed_count = 0

            for todo_file in todos_dir.glob('*.json'):
                # Check file modification time
                file_mtime = datetime.fromtimestamp(todo_file.stat().st_mtime)
                if file_mtime < cutoff_date:
                    todo_file.unlink()
                    removed_count += 1

            if removed_count > 0:
                print(f"   ✅ 已清理 {removed_count} 个超过7天的待办事项")
            else:
                print(f"   ℹ️  没有需要清理的待办事项")
        except Exception as e:
            print(f"   ❌ 清理失败: {e}")
    else:
        print(f"   ℹ️  目录不存在: {todos_dir}")


def clean_statsig_cache():
    """Clean statsig cache."""
    print("🧹 清理统计缓存...")
    statsig_dir = Path.home() / '.claude' / 'statsig'
    if statsig_dir.exists():
        try:
            shutil.rmtree(statsig_dir)
            print(f"   ✅ 已清理: {statsig_dir}")
        except Exception as e:
            print(f"   ❌ 清理失败: {e}")
    else:
        print(f"   ℹ️  目录不存在: {statsig_dir}")


def clean_projects_dir():
    """Clean projects directory."""
    print("🧹 清理 projects 目录...")
    projects_dir = Path.home() / '.claude' / 'projects'
    if projects_dir.exists():
        try:
            shutil.rmtree(projects_dir)
            print(f"   ✅ 已清理: {projects_dir}")
        except Exception as e:
            print(f"   ❌ 清理失败: {e}")
    else:
        print(f"   ℹ️  目录不存在: {projects_dir}")


def show_directory_sizes(tip):
    """Show directory sizes."""
    print(f"\n📊{tip}各目录大小：")
    try:
        # Show ~/.claude.json size
        claude_json = Path.home() / '.claude.json'
        if claude_json.exists():
            claude_json_size = claude_json.stat().st_size
            print(f"   ~/.claude.json: {format_size(claude_json_size)}")

        # Show sizes of ~/.claude
        claude_dir = Path.home() / '.claude'
        if claude_dir.exists():
            claude_dir_size = get_directory_size(claude_dir)
            print(f"   ~/.claude/ 目录大小: {format_size(claude_dir_size)}")
    except Exception as e:
        print(f"   ❌ 获取目录大小失败: {e}")


def clean_claude():
    """Clean the Claude Code JSON file and cache directories."""

    # Path to the Claude JSON file
    claude_json_path = Path.home() / '.claude.json'

    # Perform all cleaning operations
    print("🧹 Claude Code 缓存清理开始...")

    # Clean system cache
    clean_system_cache()

    # Clean old shell snapshots
    clean_shell_snapshots()

    # Clean old todos
    clean_old_todos()

    # Clean statsig cache
    clean_statsig_cache()

    # Clean projects directory
    clean_projects_dir()

    # Clean the main JSON file if it exists
    if claude_json_path.exists():
        # Get original file size
        original_size = claude_json_path.stat().st_size
        print(f"\n📁 .claude.json原始文件大小: {format_size(original_size)}")

        # Create backup
        backup_path = claude_json_path.with_suffix(f'.json.backup.{datetime.now().strftime("%Y%m%d_%H%M%S")}')
        print(f"💾 创建备份: {backup_path}")

        try:
            # Read the file
            print("📖 读取文件...")
            with open(claude_json_path, 'r') as f:
                data = json.load(f)

            # Backup original
            with open(backup_path, 'w') as f:
                json.dump(data, f, indent=2)

            # Clean all projects
            projects_count = len(data.get('projects', {}))
            data['projects'] = {}

            if projects_count > 0:
                print(f"   🗑️  已清理 {projects_count} 个项目历史记录")

            # Save cleaned data
            print("✍️  写入清理后的文件...")
            with open(claude_json_path, 'w') as f:
                json.dump(data, f, indent=2)

            # Get new file size
            new_size = claude_json_path.stat().st_size
            reduction_pct = ((original_size - new_size) / original_size) * 100

            print(f"✅ JSON文件清理成功!")
            print(f"   原始大小: {format_size(original_size)}")
            print(f"   新大小: {format_size(new_size)}")
            print(f"   减少了: {reduction_pct:.1f}%")
            print(f"💡 备份已保存到: {backup_path}")

        except json.JSONDecodeError as e:
            print(f"❌ 错误: ~/.claude.json 文件 JSON 格式无效")
            print(f"   {e}")
            return 1
        except Exception as e:
            print(f"❌ 错误: {e}")
            # Try to restore from backup if we created one
            if backup_path.exists() and not claude_json_path.exists():
                print(f"🔄 从备份恢复...")
                backup_path.rename(claude_json_path)
            return 1
    else:
        print(f"\nℹ️  ~/.claude.json 文件不存在，跳过 JSON 文件清理")

    # Show directory sizes after cleaning
    show_directory_sizes('清理后')

    print(f"\n🎉 清理完成！")
    return 0


def main():
    """Main entry point."""
    print("🧹 Claude Code 完整清理工具")
    print("=" * 40)
    print("此工具将清理以下内容：")
    print("  • 系统缓存 (~/Library/Caches/claude-cli-nodejs)")
    print("  • 旧的 shell 快照 (保留最新10个)")
    print("  • 旧的待办事项 (保留最近7天)")
    print("  • 统计缓存 (~/.claude/statsig)")
    print("  • 项目目录 (~/.claude/projects)")
    print("  • JSON 配置文件中的项目记录")

    show_directory_sizes('清理前')
    response = input("确定要继续清理吗? (y/N): ")
    if response.lower() != 'y':
        print("❌ 清理已取消")
        return 0

    return clean_claude()


if __name__ == "__main__":
    sys.exit(main())