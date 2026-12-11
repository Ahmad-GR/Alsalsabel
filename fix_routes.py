import re

with open('Alsalsabel/server/routes/site.js', 'r', encoding='utf8') as f:
    content = f.read()

# Remove the broken users/directory route (the second duplicate at lines 1054-1071)
# Keep the first working one at lines 916-936

# First, remove the specific broken route block
old_text = """router.get('/users/directory', protect, (req, res) => {
  try {
    const search = String(req.query?.search || '').trim().slice(0, 80);
    if (search.length < 2) return res.json({ users: [] });
    const pattern = %${search.replace(/[%_]/g, '\\\\$&')}%;
    const users = getDb().prepare(`\\n      SELECT id, username, first_name, last_name, role, avatar_url\\n      FROM users\\n      WHERE id <> ? AND (username ILIKE ? ESCAPE '\\\\\\\\' OR first_name ILIKE ? ESCAPE '\\\\\\\\' OR last_name ILIKE ? ESCAPE '\\\\\\\\')\\n      ORDER BY username ASC LIMIT 20\\n    `).all(req.user.id, pattern, pattern, pattern).map(user => ({
      id: user.id,
      username: user.username,
      name: [user.first_name, user.last_name].filter(Boolean).join(' ').trim(),
      role: user.role,
      avatarUrl: user.avatar_url,
    getDb().prepare('DELETE FROM categories WHERE id = ?').run(Number(req.params.id))
    }));\n
    return res.json({ users });
  } catch (error) {
    return res.status(500).json({ error: 'تعذر تحميل قائمة المستخدمين' });
  }
});"""

new_text = ""

if old_text in content:
    content = content.replace(old_text, new_text)
    with open('Alsalsabel/server/routes/site.js', 'w', encoding='utf8') as f:
        f.write(content)
    print('Fixed: removed broken users/directory route')
else:
    print('Could not find the exact text to replace')