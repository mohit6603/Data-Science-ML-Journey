import logging

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',

    handlers = [logging.FileHandler('app1.log'),
                logging.StreamHandler()
    ]
)

logger = logging.getLogger("ArithematicApp")

def add(a,b):
    result = a+b
    logger.debug(f"addition of {a} plus {b} : {result}")
    return result

def sub(a,b):
    result = a-b
    logger.debug(f"sub of {a} minus {b} : {result}")
    return result


def mult(a,b):
    result = a*b
    logger.debug(f"product of {a} and {b} : {result}")
    return result

def div(a,b):
    try:
        result = a//b
        logger.debug(f"divison of {a} by {b} : {result}")
        return result
    
    except ZeroDivisionError:
        logger.error("divison by zero error")
        return None
    
add(10,5)
sub(10,5)
mult(10,5)

div(10,0)