const fs = require('node:fs');
const path = require('node:path');
module.exports = function readEvidence(name) {
  const root = path.join(fs.realpathSync(process.cwd()), 'audit');
  const file = path.resolve(name);
  if (!file.startsWith(root + path.sep) || fs.realpathSync(file) !== file || !/\.(md|txt)$/i.test(file))
    throw Error('Use a regular .md or .txt evidence file under the project audit directory');
  const stat = fs.lstatSync(file);
  if (!stat.isFile() || stat.nlink !== 1 || stat.size > 8*1024*1024) throw Error('Unsafe or oversized evidence');
  return fs.readFileSync(file,'utf8');
};
