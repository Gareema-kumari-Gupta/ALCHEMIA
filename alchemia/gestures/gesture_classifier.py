import math


def distance(p1, p2):
    return math.sqrt((p1.x - p2.x) ** 2 + (p1.y - p2.y) ** 2)


def fist(hand):
    thumb_curled = distance(hand[3], hand[7]) < 0.10
    index_curled = distance(hand[8], hand[5]) < 0.10
    middle_curled = distance(hand[12], hand[9]) < 0.10
    ring_curled = distance(hand[16], hand[13]) < 0.10
    pinky_curled = distance(hand[20], hand[17]) < 0.10

    return (
        thumb_curled and index_curled and middle_curled and ring_curled and pinky_curled
    )


def point(hand):
    thumb_curled = distance(hand[3], hand[11]) < 0.10
    index_curled = not (distance(hand[8], hand[5]) < 0.10)
    middle_curled = distance(hand[12], hand[9]) < 0.10
    ring_curled = distance(hand[16], hand[13]) < 0.10
    pinky_curled = distance(hand[20], hand[17]) < 0.10

    return (
        middle_curled and ring_curled and pinky_curled and thumb_curled and index_curled
    )

def open_palm(hand):

    index_extended = hand[8].y < hand[6].y
    middle_extended = hand[12].y < hand[10].y
    ring_extended = hand[16].y < hand[14].y
    pinky_extended = hand[20].y < hand[18].y

    return (
        index_extended
        and middle_extended
        and ring_extended
        and pinky_extended
    )


def peace(hand):
    thumb_curled = distance(hand[4], hand[15]) < 0.10
    index_curled = not (distance(hand[8], hand[5]) < 0.10)
    middle_curled = not (distance(hand[12], hand[9]) < 0.10)
    ring_curled = distance(hand[16], hand[13]) < 0.10
    pinky_curled = distance(hand[20], hand[17]) < 0.10

    return (
        thumb_curled and ring_curled and pinky_curled and index_curled and middle_curled
    )
