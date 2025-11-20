def top_n (items, n):
    """Return the top n items in an array, in desc order.
    
    Args:
       items(array): list or array-like object
       n(int): num of items to return
       
    Return:
       array: top n items, in desc order
       
    Egs:
      >>> top_n([8,2,3,7,4], 3)
      [8,7,3]
    """
for i in range(n):
    for j in range(len(items)-1-i):
        
        if items[j] > items[j+1]:
            items[j], [j+1] = items[j+1], items[j]
        
# Get the last two items
top_n = items[-n:]

#Return in desc order
return top_n[::-1]