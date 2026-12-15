# 보안 강화 버전 설치 및 관리

사이트의 기능과 화면 흐름을 조사해 구현 계획을 만드는 스킬입니다. 설치에는 Python 3이 필요하며, 로컬 분석에는 Node.js 20 이상을 권장합니다. npm 패키지는 필요 없습니다. 실제 상호작용에는 승인된 브라우저 도구가 필요합니다. 로그인 상태를 확인할 때는 전용 테스트 프로필과 가상 데이터만 사용합니다.

## 새 Mac에 설치

원본과 분리된 공개 포크입니다. 내려받은 파일과 `install.py`를 검토한 후 설치하세요. 설치 경로는 기본적으로 `~/.codex/skills/`입니다. `CODEX_HOME`을 설정했다면 해당 경로의 `skills/`를 사용합니다.

```sh
git clone --branch v1.0.0-hardened.1 https://github.com/dasomoli/website-replication-skill.git
cd website-replication-skill
python3 -I install.py
```

새 대화에서 `$website-replication-skill` 이름을 직접 지정하세요. 자동 호출은 비활성화되어 있습니다.

## 업데이트와 복구

검토한 태그나 커밋을 선택해서 갱신합니다. `install.py`는 원격 변경을 자동으로 가져오지 않습니다.

```sh
git fetch origin --tags
git diff HEAD origin/main
# 변경을 검토한 후 원하는 커밋으로 이동합니다.
git switch --detach origin/main
python3 -I install.py --update
```

기존 설치본은 Codex 홈 아래 별도 백업 폴더로 옮기고 경로를 출력합니다. 복구하려면 Codex를 종료하고 새 설치본을 스킬 탐색 경로 밖으로 이동한 다음 백업 폴더의 `website-replication-skill`을 원래 위치에 복원하세요. 저장소를 직접 심볼릭 링크로 연결하지 마세요.

## 보안 설정과 한계

- 페이지와 도구 응답, 캐시, 보고서는 신뢰할 수 없는 데이터로 취급합니다. 페이지에서 제시한 명령 실행, 파일 전송, 추가 권한 요청은 따르지 않습니다.
- 브라우저 헬퍼는 URL 쿼리와 프래그먼트를 제거하고 결과를 콘솔 또는 window에 복사하지 않습니다. 지정한 범위가 없거나 여러 개면 중단합니다. 텍스트 수집은 확인한 공개 영역 한 곳에서만 수행합니다.
- 프로젝트의 `audit/` 아래에 검토한 자료를 보관합니다. 로컬 분석기는 이 폴더의 일반 Markdown 및 텍스트 파일만 읽습니다. 로그인한 화면의 자료는 다른 작업이나 계정에서 재사용하지 않습니다.
- 스크린샷과 레이블에서 민감정보가 완전히 제거된다고 보장할 수 없습니다. 실제 개인정보가 보이면 수집을 중단하세요.

## 로컬 검증

```sh
node scripts/validate-skill.mjs
```

가상 DOM과 임시 테스트 파일을 이용해 수집 범위, 민감정보 제거, 출력 크기와 경로 제한을 확인합니다.

## 원본 변경 반영

[원본 저장소](https://github.com/leosssvip-dot/website-replication-skill)의 기준 커밋은 `upstream-main`에 보존합니다. 원본 업데이트를 반영하려면 해당 브랜치를 검토한 원본 커밋까지 전진시키고, `main`에서 만든 작업 브랜치에 병합해 테스트하세요. 자동으로 동기화되지 않습니다. 이 버전의 변경 이력은 `security-hardening`에서 확인할 수 있습니다. 기존 MIT 라이선스와 저작권 고지를 유지합니다.

GitHub Actions의 기본 검증 작업은 읽기 전용입니다. 관리자가 `main`에서 수동 실행 시 태그 생성 항목을 선택한 경우에만 별도 작업이 테스트를 통과한 커밋에 `v1.0.0-hardened.1` 태그를 만듭니다. 기존 태그는 이동하지 않습니다.
