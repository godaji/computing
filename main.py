import logging
from log import log

###############################################################################
def sum(a, b):
    c = a + b
    log.debug("""c(%d) = a(%d) + b(%d)
    asdfasdfasdfasdfasdfasdfasdfasdfasdfasdfasdfasdfsadf
    """, c, a, b)
    return c

log.setLevel(logging.DEBUG)

d = sum(1, 2)
log.info("d=%d", d)
