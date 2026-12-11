with open('Alsalsabel/server/routes/site.js', 'r', encoding='utf8') as f:
    content = f.read()

# Check 1: Balanced backticks for template literals
backticks = content.count('\`')
print(f'1. Backticks (template literals): {backticks} (should be even)')

# Check 2: Balanced parentheses and braces
open_parens = content.count('(')
close_parens = content.count(')')
open_braces = content.count('{')
close_braces = content.count('}')
print(f'2. Parentheses: open={open_parens}, close={close_parens}, balanced={open_parens == close_parens}')
print(f'3. Braces: open={open_braces}, close={close_braces}, balanced={open_braces == close_braces}')

# Check 3: Router method definitions
import re
router_defs = re.findall(r'router\.(\w+)\(', content)
print(f'4. Router method definitions: {len(router_defs)}')

# Check 4: Unique methods
methods = set()
for defn in router_defs:
    m = re.search(r'router\.(\w+)\(', defn)
    if m:
        methods.add(m.group(1))
print(f'5. Router methods: {sorted(methods)}')

# Check 5: Look for routes missing protect middleware
# Actually, let's just list all routes with their protect status
print(f'\\n6. Checking routes with protect middleware...')
# Find all router definitions
route_pattern = r'router\.(\w+)\([^)]+\)'
routes = re.findall(route_pattern, content)
print(f'   Total route definitions found: {len(routes)}')

# Check 6: Look for any 'return res.' that might be problematic
returns = re.findall(r'return res\.(\w+)', content)
print(f'7. return res.* statements: {len(returns)}')
unique_returns = set(returns)
print(f'   Unique: {unique_returns}')

# Check 7: Check for async functions
async_count = content.count('async function') + content.count('async (req')
print(f'8. Async function patterns: {async_count}')

# Check 8: Look for try/catch patterns
try_count = len(re.findall(r'try \{', content))
catch_count = len(re.findall(r'catch', content))
print(f'9. try/catch: try={try_count}, catch={catch_count}')

print('\\n=== All checks complete ===')