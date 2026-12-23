import sys
from pathlib import Path
base=Path(__file__).resolve().parent
assert sys.version_info >= (3,11), 'Python 3.11 이상 필요'
files=['data/orders.csv','data/refunds.csv','sales.py'] if (base/'sales.py').exists() else ['site/index.html','site/rule.js','site/docs.js','release.py']
for f in files: (base/f).read_text(encoding='utf-8-sig')
print('준비 완료',sys.version.split()[0])
