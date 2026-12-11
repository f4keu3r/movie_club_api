from random import randrange

from .models import Opinion


def random_opinion():
    quantity = Opinion.query.count()
    if quantity == 0:
        return None

    offset_value = randrange(quantity)

    opinion = Opinion.query.offset(offset_value).first()
    return opinion
