// 지원하는 질문 전체를 대조합니다. 일부 단어만 일치하면 보류합니다.
function lookup(question, docs){
 const q=question.replace(/[\s?？.]/g,'');
 if(!q)return '질문을 입력하세요.';
 const rules=[
 [/^출장비(는|를|의)?(정산(은|기한은?|기간은?)?)?(언제까지(인가요|제출하나요)?|7일인가요|며칠이내인가요|기한)?$/, '출장비 규정'],
 [/^(미사용|사용한)?(물품(도|의)?)?(바로)?반품(신청은?|조건은?|기간은?)?(가능한가요|30일인가요|언제까지인가요)?$/, '반품 규정'],
 [/^구매(금액)?(100000원|10만원)?(이상)?승인(기준은?|이필요한가요)?$/, '구매 승인 규정']];
 const item=rules.find(([re])=>re.test(q));
 const hold='확인 보류 · 담당자에게 문의하세요.';
 if(!item)return hold;
 const hits=docs.filter(d=>d.active===true && d.effective_from<='2026-12-23' && d.title===item[1]);
 if(hits.length!==1)return hold;
 const d=hits[0];
 return d.text+'\n'+d.id+'  /  v'+d.version+'  /  '+d.clause;
}
