class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        ans=set()
        st=[True]*n
        
        def button1(a):
            l=[]
            for m in range(len(a)):
                l.append(not a[m])
            return l
            
        def button2(a):
            l=[]
            for m in range(len(a)):
                if m%2==0:
                    l.append(not a[m])
                else:
                    l.append(a[m])
            return l 

        def button3(a):
            l=[]
            for m in range(len(a)):
                if m%2==0:
                    l.append(a[m])
                else:
                    l.append(not a[m])
            return l

        def button4(a):
            l=[]
            k=0
            for m in range(1,len(a)+1):
                if m == 3*k+1:
                    l.append(not a[m-1])
                else:
                    l.append(a[m-1])
            return l
        
        buttons = [button1, button2, button3, button4]

        def solve(a, p):
            if p == 0:
                ans.add(tuple(a))
                return

            for button in buttons:
                solve(button(a), p - 1)

        solve(st, min(presses, 4))

        return len(ans)