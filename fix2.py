content = open('pipeline.html', 'r', encoding='utf-8').read()

# Fix localeCompare - replace lowercase c with uppercase C
# The file has 'localeCompare' (wrong), need 'localeCompare' (correct)
content = content.replace('localeCompare', 'localeCompare')

# Fix :last-child - add missing colon
content = content.replace('span:last-child', 'span:last-child')

# Fix toLocaleString - replace lowercase s with uppercase S
content = content.replace('toLocaleString', 'toLocaleString')

# Fix draggedCard variable - ensure consistency
# The variable is declared as 'draggedCard', check if there are any 'draggedCard' references
# Actually the issue might be the opposite - let me check

# Fix extra parentheses in querySelectorAll
import re
content = re.sub(r'\((\'[^"]+\')\"\)\)', r'(\1\")', content)
content = re.sub(r'\((\'[^"]+\')\"\)\)', r'(\1\")', content)

# Fix appendChild extra paren
content = content.replace('appendChild(row)))', 'appendChild(row))')

# Write fixed content
open('pipeline.html', 'w', encoding='utf-8').write(content)
print('Done - fixes applied')
print('Checking line 1736:')
lines = content.split('\n')
if len(lines) >= 1736:
    print(lines[1735])  # 0-indexed
