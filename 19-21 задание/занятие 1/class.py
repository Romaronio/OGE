# def g(s, p, end):
#     if s >= 20:
#         return p in end
#     if p > max(end):
#         return False
#     if ((p + 1) % 2) == (end[0] % 2):
#         return g(s + 1, p + 1, end) or g(s + 2, p + 1, end) or g(s * 2, p + 1, end)
#     if ((p + 1) % 2) != (end[0] % 2):
#         return g(s + 1, p + 1, end) and g(s + 2, p + 1, end) and g(s * 2, p + 1, end)
#
#
# print([s for s in range(1, 21) if g(s, 0, [2])])
# # for s in range(1, 21):
# #     if g(s, 0, [2]) == True:
# #         print(s)
# print("-------------")
#
# print([s for s in range(1, 21) if not(g(s, 0, [1])) and g(s, 0, [3])])
# # for s in range(1, 21):
# #     if not(g(s, 0, [1])) and g(s, 0, [3]):
# #         print(s)
# print("-------------")
# #
# # for s in range(1, 21):
# #     if g(s, 0, [2, 4]) and not(g(s, 0, [2])):
# #         print(s)
# #
# print([s for s in range(1, 21) if g(s, 0, [2, 4]) and not(g(s, 0, [2]))])



# def g(s, p, end):
#     if s >= 20:
#         return p in end
#     if p > max(end):
#         return False
#     h = [g(s + 1, p + 1, end), g(s + 2, p + 1, end), g(s * 2, p + 1, end)]
#     return any(h) if ((p + 1) % 2) == (end[0] % 2) else all(h)
#
# print([s for s in range(1, 21) if g(s, 0, [2])])
# print([s for s in range(1, 21) if not(g(s, 0, [1])) and g(s, 0, [3])])
# print([s for s in range(1, 21) if g(s, 0, [2, 4]) and not(g(s, 0, [2]))])


# def g(s, p, end):
#     if s >= 125:
#         return p in end
#     if p > max(end):
#         return False
#     if ((p + 1) % 2) == (end[0] % 2):
#         return g(s + 2, p + 1, end) or g(s + 4, p + 1, end) or g(s * 2, p + 1, end)
#     if ((p + 1) % 2) != (end[0] % 2):
#         return g(s + 2, p + 1, end) and g(s + 4, p + 1, end) and g(s * 2, p + 1, end)
#
#
# print([s for s in range(1, 200) if g(s, 0, [2])])
# print([s for s in range(1, 200) if g(s, 0, [3])])
# print([s for s in range(1, 200) if not(g(s, 0, [2])) and g(s, 0, [2, 4])])


# 61, 31 57, 55


# +1, +2, *2
# def g(s, p, end):
#     if s >= 36:
#         return p in end
#     if p > max(end):
#         return False
#     if ((p + 1) % 2) == (end[0] % 2):
#         return g(s + 1, p + 1, end) or g(s + 2, p + 1, end) or g(s * 2, p + 1, end)
#     else:
#         return g(s + 1, p + 1, end) and g(s + 2, p + 1, end) and g(s * 2, p + 1, end)
#
#
# print([s for s in range(1, 40) if g(s, 0, [2])])
#
# print([s for s in range(1, 40) if g(s, 0, [3])])
#
# print([s for s in range(1, 40) if g(s, 0, [2, 4]) and not(g(s, 0, [2]))])




































