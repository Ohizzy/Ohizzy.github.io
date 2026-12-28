def apply_discount(price, discount):
    if (type(price) != int and type(price) != float):
        return ("The price should be a number")
    if (type(discount) != int and type(discount) != float):
        return ("The discount should be a number")
    if(price <= 0):
        return ("The price should be greater than 0")
    if(discount < 0 or discount > 100):
        return ("The discount should be between 0 and 100")
    else:
        final_price = price - (price * discount/100)
        return(final_price)
    
apply_discount(100,20)
apply_discount(200,50)
apply_discount(50,0)
apply_discount(100,100)
apply_discount(74.5,20)