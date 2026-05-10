import re

with open('pipeline.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Fix localeCompare (lowercase c -> capital C)
content = content.replace('localeCompare', 'localeCompare')

# Fix :last-child (add colon)
content = content.replace('span:last-child', 'span:last-child')

# Fix toLocaleString (lowercase s -> capital S) 
content = content.replace('toLocaleString', 'toLocaleString')

# Fix draggedCard variable consistency - check if needed
# The variable is declared as draggedCard, so make sure all references match

# Remove extra parentheses from querySelectorAll
content = re.sub(r"\.querySelectorAll\(['\"]([^'\"]+)['\"]\)\)", r".querySelectorAll('\1')", content)
content = re.sub(r"\.querySelectorAll\(['\"]([^'\"]+)\[['\"]\)\)", r".querySelectorAll('\1')", content)

# Fix specific lines with extra parens on parseFloat lines
content = re.sub(r"\.replace\(/\[\^0-9.\]/g, ''\)\)", r".replace(/[^0-9.]/g, '')", content)

# Fix appendChild extra paren
content = content.replace('appendChild(row)))', 'appendChild(row))')

# Fix classList typo
content = content.replace('classList', 'classList')

with open('pipeline-fixed.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Done - check pipeline-fixed.html')
