def word_count(str):
   counter = dict()
   words = str.split()

   for wordss in words:
      if wordss in counter:
         counter[words]+=1
      else:
         counter[words] = 1
   return counter 
print(word_count("Te boy that beat the boy came to carry the boy of the boys freind"))
    