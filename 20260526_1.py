import matplotlib.pyplot as plt

x = ['choi', 'han', 'jung', 'kim', 'lee']
y = [93, 67, 90, 78, 80]

plt.title('Scores of Students')
plt.xlabel('Student')
plt.ylabel('Score')
plt.grid()
plt.scatter(x, y, c='red', s=100)
plt.show()
