test_dict = {'gfg' : {'x' : 5, 'y' : 6}, 'is' : {'x' : 1, 'y' : 4},'best' : {'x' : 8, 'y' : 3}}
  
print("The original dictionary is : " + str(test_dict))
  
res = [(key, tuple(sub[key] for sub in test_dict.values()))for key in test_dict['gfg']]
  

print("The grouped dictionary : " + str(res)) 
