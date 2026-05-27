
def basketItems(request):

    if request.user.is_authenticated:
        
        basket_count = request.user.basket.filter(status = 'Opened')[0].item_count()
    else:
        basket_count = 0



    return {'basketItemsCount': basket_count}