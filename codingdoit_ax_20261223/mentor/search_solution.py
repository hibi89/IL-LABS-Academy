"""어휘 검색 기반 교육용 정답. 임베딩·LLM·인증·실서비스 RAG는 포함하지 않습니다."""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / 'lesson_03'

def retrieve(question, documents, as_of='2026-12-23'):
    if not isinstance(question, str) or not question.strip():
        return {'status': 'NEEDS_REVIEW', 'reason': '질문을 입력하세요.', 'sources': []}
    tokens = set(re.findall(r'[가-힣a-zA-Z0-9]+', question.lower()))
    matches = []
    for d in documents:
        if not d['active'] or d['effective_from'] > as_of:
            continue
        haystack = (d['title'] + ' ' + d['text']).lower()
        score = sum(1 for token in tokens if token in haystack)
        if score:
            matches.append((score, d))
    if not matches:
        return {'status': 'NEEDS_REVIEW', 'reason': '일치하는 원문 근거가 없습니다.', 'sources': []}
    matches.sort(key=lambda p: (-p[0], p[1]['id']))
    sources = [{k: doc[k] for k in ['id', 'title', 'version', 'clause', 'text']}
               for _, doc in matches[:2]]
    # 자동 생성한 답이 아니라 검색된 근거입니다. 의미 적합성은 사람이 확인합니다.
    return {'status': 'EVIDENCE_FOUND', 'question': question, 'sources': sources,
            'note': '키워드 일치는 정답 보장이 아닙니다. 원문을 읽고 답변 가능 여부를 판단하세요.'}

if __name__ == '__main__':
    docs = json.loads((BASE / 'data/policies.json').read_text(encoding='utf-8'))
    question = ' '.join(sys.argv[1:]) if len(sys.argv) > 1 else '출장비 정산'
    result = retrieve(question, docs)
    out = BASE / 'output'
    out.mkdir(exist_ok=True)
    (out / 'evidence.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(result, ensure_ascii=False, indent=2))
