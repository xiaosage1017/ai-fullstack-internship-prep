import numpy as np
# 文本向量化，判断两个文本的的相似程度-->用于再向量数据库匹配，检索

def get_dot(v1, v2):
    """计算点积"""
    return float(np.dot(v1, v2))


def get_norm(v):
    """计算向量的 L2 范数"""
    return float(np.linalg.norm(v))


def cosine_similarity(v1, v2):
    v1 = np.asarray(v1, dtype=float)
    v2 = np.asarray(v2, dtype=float)

    if v1.shape != v2.shape:
        raise ValueError("两个向量的维度必须相同")

    norm1 = get_norm(v1)
    norm2 = get_norm(v2)

    if norm1 == 0 or norm2 == 0:
        raise ValueError("向量不能为零向量")

    return get_dot(v1, v2) / (norm1 * norm2)


if __name__ == "__main__":
    a = [1, 2, 3]
    b = [2, 4, 6]
    c = [-1,-3,-3]
    print("dot:", get_dot(a, b))
    print("norm a:", get_norm(a))
    print("norm b:", get_norm(b))
    print("norm b:", get_norm(c))
    print("cosine_ab:", cosine_similarity(a, b))
    print("cosine_ac", cosine_similarity(a, c))
