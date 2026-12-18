# Listing 3.5 (book code, exactly as printed)
# Bad: what do these variables represent?
a = 1500
b = 0.2
c = a * (1 - b)
 
# Good: the names tell the story
gross_price = 1500
discount_rate = 0.2
net_price = gross_price * (1 - discount_rate)
