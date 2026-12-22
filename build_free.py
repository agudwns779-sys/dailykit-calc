#!/usr/bin/env python3
# 오피스킷 v2.2 무료 풀버전 빌드: 구매자 잠금판(officekit.html)에서 잠금 게이트만 제거하고
# 무료판 배너·브랜딩을 얹는다. 도구 허용목록(OK_FREE_TOOLS)은 쓰지 않으므로 전체 도구가 열린다.
import re, sys, pathlib

src = pathlib.Path("officekit.html").read_text(encoding="utf-8")

def sub_once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        sys.exit(f"[FAIL] {label}: expected 1 occurrence, found {n}")
    return text.replace(old, new, 1)

# 1) 타이틀
src = sub_once(src,
    "<title>오피스킷 v2.2 · 데일리킷 아머리</title>",
    "<title>데일리킷 오피스킷 v2.2 · 무료 풀버전</title>", "title")

# 1-b) 구매자 인증판 전용 noindex 메타 제거 (무료판은 색인 허용)
src = src.replace('<meta name="robots" content="noindex,nofollow">\n', '')

# 2) 무료 모드 플래그: OK_FREE=false (도구 필터링 없음) + 풀버전 표식
src = sub_once(src,
    "<script>window.OK_FREE=false;</script>",
    "<script>window.OK_FREE=false;window.OK_FREE_FULL=true;</script>", "OK_FREE flag")

# 3) 레일 브랜드
src = sub_once(src,
    "<div><b>OFFICEKIT</b><span>armory v2</span></div>",
    "<div><b>DAILYKIT</b><span>officekit v2.2 free</span></div>", "rail brand")

# 4) 스플래시 홈 브랜드
src = sub_once(src,
    '<span class="home-brand" aria-hidden="true">OFFICEKIT</span>',
    '<span class="home-brand" aria-hidden="true">DAILYKIT</span>', "home brand")

# 5) 캐비닛 브랜드 블록
src = sub_once(src,
    '<span class="k">OFFICEKIT</span>\n            <span class="o">Manners · Maketh · Workday</span>\n            <span class="s">비밀 캐비닛</span>',
    '<span class="k">DAILYKIT</span>\n            <span class="o">OfficeKit v2.2 · Free Full</span>\n            <span class="s">무료 풀버전 · 지인 공유용</span>', "brand block")

# 6) 무료판 배너 삽입 (cornice 아래, 도구 선반 위)
banner = ('        <div class="free-banner" role="note"><b>DAILYKIT 무료 풀버전</b>'
          '<span>결제·잠금 없이 전 도구 사용 — 인테리어 실무 4종 · 사격장 · 수식 52종 · 기록 저장/불러오기까지 그대로. '
          '피드백은 언제든 환영합니다.</span></div>\n')
src = sub_once(src, '        <div id="shelfTools" class="shelf-tools">',
               banner + '        <div id="shelfTools" class="shelf-tools">', "free banner")

# 7) 구매자 인증 모달(ovLock) 제거
ovlock = '''<div class="ov" id="ovLock"><div class="dlg" style="max-width:400px">
  <h3>오피스킷 인증</h3>
  <div class="tiny" id="lockMsg">구매자 인증코드를 입력하세요.</div>
  <input type="text" id="lockCode" placeholder="DK-OFFICE-XXXX" style="margin-top:10px" autocomplete="off">
  <div class="btns"><button class="btn primary" id="lockGo">열기</button></div>
</div></div>

'''
src = sub_once(src, ovlock, "", "ovLock modal")

# 8) 잠금 게이트 + 코드 스크립트 제거
m = re.search(r'<div class="ov on" id="lockGate".*?</script>\n', src, re.S)
if not m:
    sys.exit("[FAIL] lockGate block not found")
if src.count('id="lockGate"') != 1:
    sys.exit("[FAIL] lockGate appears more than once")
src = src[:m.start()] + src[m.end():]

pathlib.Path("officekit-free.html").write_text(src, encoding="utf-8")
print("build ok:", len(src), "bytes")
