l = ["Bhopal", "Indore", "Gwalior", "Jabalpur", "Ujjain", "Sagar", "Satna", "Rewa"]
print("The list of cities is:", l)
print("The first four cities are:", l[:4])
print("The last four cities are:", l[-4:])
l.append("Dewas")
print("Updated list of cities is:", l)

t = tuple(l)
print("The tuple of cities is:", t)