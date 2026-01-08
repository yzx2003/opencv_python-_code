def find_ranking():
    # 用一个字典来表示每位老师的预测结果
    predictions = {
        'Z': {'甲': 1, '乙': 3},
        'L': {'丙': 1, '丁': 4},
        'T': {'丁': 2, '甲': 3}
    }
    # 统计每个学生被预测的排名次数
    student_ranks = {'甲': 0, '乙': 0, '丙': 0, '丁': 0}
    for teacher, prediction in predictions.items():
        for student, rank in prediction.items():
            student_ranks[student] += 1 if student_ranks[student] != rank else 0

    # 找出每个学生预测排名次数为1的学生
    result = {rank: student for student, rank_count in student_ranks.items() if rank_count == 1}

    return result
def main():
    result = find_ranking()
    if len(result) == 4:
        print("甲乙丙丁的排名分别是：")
        print("甲：", result['甲'])
        print("乙：", result['乙'])
        print("丙：", result['丙'])
        print("丁：", result['丁'])
    else:
        print("无法确定排名")
if __name__ == "__main__":
    main()
