import logging

from log import log


def sum(a, b):
    c = a + b
    log.debug("c(%d) = a(%d) + b(%d):", c, a, b)
    return c

log.setLevel(logging.INFO)


d = sum(1, 2)
log.info("d(%d)", d)
