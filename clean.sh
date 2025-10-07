#!/bin/bash

# 安全清理 Claude Code 缓存脚本

echo "Claude Code 缓存清理开始..."

# 清理系统缓存
echo "清理系统缓存..."
rm -rf ~/Library/Caches/claude-cli-nodejs/*

# 清理旧的 shell 快照（保留最近10个）
echo "清理旧的 shell 快照..."
find ~/.claude/shell-snapshots/ -name "*.sh" -type f | sort -r | tail -n +11 | xargs rm -f 2>/dev/null

# 清理旧的待办事项（保留最近7天）
echo "清理旧的待办事项..."
find ~/.claude/todos/ -name "*.json" -type f -mtime +7 -delete 2>/dev/null

# 清理统计缓存
echo "清理统计缓存..."
rm -rf ~/.claude/statsig/*

# 清理统计缓存
echo "清理projects目录..."
rm -rf ~/.claude/projects/*

# 清理.claude.json文件
echo "清理.claude.json文件"
python3 clean-claude-json.py

# 显示清理后的大小
echo "清理后各目录大小："
du -sh ~/.claude.json 2>/dev/null | sort -hr
du -sh ~/.claude/* 2>/dev/null | sort -hr
echo ""
echo "清理完成！"
