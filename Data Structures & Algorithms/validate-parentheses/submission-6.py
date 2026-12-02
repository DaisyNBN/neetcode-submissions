# class Solution:
#     def isValid(self, s: str) -> bool:

#         #num of chars always even--? Not-->false
#         #index and value of each char


#         open_b = ['(','{','[']
#         close_b = [')','}',']']
#         stack_b= []
#         #if last ele in stack is corrsponfing, pop that one
#         n = int(len(s))
#         if n%2==1:
#             return False

#         else:
#             for index, val in enumerate(s):
#                 if val in open_b:
#                     stack_b.append(val)
#                 else:
#                     #find true match of closing bracket
#                     match = open_b[close_b.index(val)]
#                     print(match)
#                     if  match not in stack_b or match!= stack_b[-1]:
#                         return False
#                     else:
#                         stack_b.pop(-1)



   
#         if len(stack_b)==0:
#             return True
#         else:
#             return False

        
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }
        #print(closeToOpen)

        for c in s:
            if c in closeToOpen:
                
                if stack and stack[-1] == closeToOpen[c]:
                    
                    #print(closeToOpen[c]) #get value of key
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False



        
        