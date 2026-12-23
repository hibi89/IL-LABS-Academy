/* 새로 작성한 교육용 정답. 원본 포트폴리오의 제품 소스가 아닙니다. */
function compare(received, returned, billed, unitPrice) {
  const values = [received, returned, billed, unitPrice];
  if (!values.every(Number.isSafeInteger) || values.some(n => n < 0)) {
    throw new Error('수량과 단가는 0 이상의 안전한 정수로 입력하세요.');
  }
  if (returned > received) throw new Error('반품 수량은 입고 수량보다 클 수 없습니다.');
  const net = received - returned;
  const difference = (billed - net) * unitPrice;
  if (!Number.isSafeInteger(difference)) throw new Error('계산 가능한 금액 범위를 넘었습니다.');
  return { net, difference };
}
if (typeof module !== 'undefined') module.exports = { compare };
