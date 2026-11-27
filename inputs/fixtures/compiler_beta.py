import json, pathlib, sys
text = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8')
print(json.dumps({'accepted': 'missing' not in text, 'diagnostics': [] if 'missing' not in text else [{'category':'type','span':[12,19]}]}, ensure_ascii=False))
