class Solution:
	def addMat(self, a, b):
		# Code here
		res=[[0]*3 for _ in range(3)]
		for i in range(len(a)):
		    for j in range(len(a)):
		        a[i][j]+=b[i][j]
		for r in res:
		    return r