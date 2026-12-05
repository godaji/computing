"""
app_template.py — logging 설정 템플릿
파일명 + 라인번호를 자동으로 기록합니다.
"""

import logging
import sys


def setup_logger(
    name: str = __name__,
    level: int = logging.INFO,
    log_file: str | None = None,
) -> logging.Logger:
    """파일명:라인번호를 포함하는 로거를 구성해 반환합니다.

    Args:
        name:     로거 이름 (모듈별로 __name__ 사용 권장)
        level:    로그 레벨 (logging.DEBUG / INFO / WARNING ...)
        log_file: 지정하면 파일에도 함께 기록. None이면 콘솔만.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # 중복 핸들러 방지 (재호출 시 로그가 여러 번 찍히는 것 방지)
    if logger.handlers:
        return logger

    # %(filename)s:%(lineno)d  ← 호출 지점의 파일명과 라인번호
    fmt = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s | "
            "%(filename)s:%(lineno)d | %(funcName)s() | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # 콘솔 핸들러
    console = logging.StreamHandler(sys.stdout)
    console.setFormatter(fmt)
    logger.addHandler(console)

    # 파일 핸들러 (선택)
    if log_file:
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setFormatter(fmt)
        logger.addHandler(file_handler)

    # 루트 로거로의 전파 차단 (중복 출력 방지)
    logger.propagate = False
    return logger


# 모듈 레벨에서 한 번만 구성
log = setup_logger(__name__, level=logging.DEBUG, log_file="app.log")


def do_work(x: int) -> int:
    log.debug("do_work 진입, x=%s", x)
    if x < 0:
        log.warning("음수 입력 감지: %s", x)
    result = x * 2
    log.info("계산 완료: %s -> %s", x, result)
    return result


def main() -> None:
    log.info("애플리케이션 시작")
    try:
        do_work(10)
        do_work(-3)
    except Exception:
        # exception()은 traceback까지 자동 기록
        log.exception("처리 중 예외 발생")
    finally:
        log.info("애플리케이션 종료")


if __name__ == "__main__":
    main()