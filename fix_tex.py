#!/usr/bin/env python3
"""第五轮（收尾）：在 fix_tex4.py 的输出上做最后的通用微调，并去掉“按题目名特判”的写法。
用法: python3 fix_tex5.py 上一轮输出.tex 新.tex"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()

def sub(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'命中 {n} 次（期望 {count} 次）：\n{old[:90]!r}')
    s = s.replace(old, new)

# 1) 去掉对 chord 的特判：所有题统一用 3.2pt（四题里有三题就是这个值）
sub('\n    \\def\\firstgap{3.2pt}\\def\\tmpa{#2}\\def\\tmpb{chord}\\ifx\\tmpa\\tmpb\\def\\firstgap{0.9pt}\\fi%', '')
sub('\\vspace{\\firstgap}', '\\vspace{3.2pt}')

# 2) 小标题前间距：20.25pt 让每个小标题比 std 低约 0.5pt，累计起来把第 7 页末行挤到了下一页
sub('\\vspace{20.25pt}', '\\vspace{19.75pt}')

# 3) 代码块：上方恢复默认；下方 4.7pt→5.3pt（抵消上一条造成的 0.5pt）
sub('\\lstset{aboveskip=5.3pt, belowskip=4.7pt}', '\\lstset{belowskip=5.3pt}')

open(dst, 'w', encoding='utf-8').write(s)
print('完成 ->', dst)