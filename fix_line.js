const fs = require('fs');
let content = fs.readFileSync('Alsalsabel/server/routes/site.js', 'utf8');
const lines = content.split('\n');
// Remove line 950 (index 949) which has the extra '});'
lines.splice(949, 1);
fs.writeFileSync('Alsalsabel/server/routes/site.js', lines.join('\n'));
console.log('Fixed: removed extra closing bracket on line 950');