# first parameter is data(list/tuple etc), second parameter is filterlogic(function) return boolean
def myfilter(data, filterlogic):
    result=[]
    for item in data:
        if filterlogic(item):
            result.append(item)
    return result

def filterlogic1(x):
    return x > 500

print(myfilter([34,435,3435,33,435366,3434,35,65,34], lambda x: x % 5==0))
print(myfilter(["apple", "banana", "cherry", "date","Eagle","Prince","Excellent"], 
        lambda x: x[0] in ['A', 'a','E', 'e', 'I', 'i', 'O', 'o', 'U', 'u']))
print(myfilter([100,200,300,400,500,600,700,800,900], filterlogic1))