"""문서 검색 과제. 이것만으로 LLM/RAG 구현이 완료되는 것은 아닙니다."""
import json
from pathlib import Path

def retrieve(question, documents):
    # TODO: active 문서만 선택 / 질문 키워드와 원문 대조 / 문서 ID와 조항 반환
    # TODO: 근거가 없으면 NEEDS_REVIEW 반환
    raise NotImplementedError('문서 근거 검색을 구현하세요.')

if __name__ == '__main__':
    docs = json.loads((Path(__file__).parent / 'data/policies.json').read_text(encoding='utf-8'))
    print(retrieve('출장비 정산', docs))
