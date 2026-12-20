import math
train=[ ((150,7.0),"apple"),((170,7.4),"apple"),((140,6.8),"apple")
       ((110,4.0),"banana"),((120,3.8),"banana"),((105,4.2),"banana")
    ]
def predict(item):
    """Copy the label of the closest training example."""
    nearest=min(train,key=lambda example:math.dist(example[0],item))
    return nearest[1]
test=[((160,7.2),"apple"),((15,3.9),"banana"),(())]