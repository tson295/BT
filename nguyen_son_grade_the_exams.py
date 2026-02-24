import pandas as pd
import numpy as np
import os
import re

def grade_exams():
    # Đáp án chuẩn theo Task 3
    answer_key = "B,A,D,D,C,B,D,A,C,C,D,B,A,B,A,C,B,D,A,C,A,A,B,D,D".split(',')
    
    while True:
        # Nhập tên file (Task 1)
        filename_input = input("Enter a class file to grade (i.e. class1 for class1.txt): ")
        
        # Xử lý linh hoạt nếu người dùng nhập 'class1' hoặc 'class1.txt'
        if filename_input.endswith('.txt'):
            full_path = filename_input
            base_name = filename_input.replace('.txt', '')
        else:
            full_path = filename_input + ".txt"
            base_name = filename_input

        try:
            with open(full_path, 'r') as f:
                lines = f.readlines()
            print(f"Successfully opened {full_path}")
            break
        except FileNotFoundError:
            print("File cannot be found.")

    print("**** ANALYZING ****")
    
    valid_data = []
    invalid_count = 0
    valid_count = 0

    # Task 2: Phân tích từng dòng
    for line in lines:
        line = line.strip()
        if not line: continue 
        
        parts = line.split(',')
        
        # 1. Kiểm tra số lượng giá trị (phải là 26)
        if len(parts) != 26:
            print(f"Invalid line of data: does not contain exactly 26 values:")
            print(line)
            invalid_count += 1
            continue
            
        # 2. Kiểm tra định dạng ID (N + 8 chữ số)
        student_id = parts[0]
        if not re.match(r'^N\d{8}$', student_id):
            print(f"Invalid line of data: N# is invalid")
            print(line)
            invalid_count += 1
            continue
            
        valid_data.append(parts)
        valid_count += 1

    if invalid_count == 0:
        print("No errors found!")

    # Task 3: Chấm điểm và thống kê
    print("**** REPORT ****")
    print(f"Total valid lines of data: {valid_count}")
    print(f"Total invalid lines of data: {invalid_count}")

    if valid_count > 0:
        df = pd.DataFrame(valid_data)
        student_ids = df.iloc[:, 0]
        answers = df.iloc[:, 1:].values
        
        np_key = np.array(answer_key)
        all_scores = []

        for student_ans in answers:
            # Chấm điểm theo rubric
            score = 0
            for i in range(25):
                if student_ans[i] == "": # Bỏ trống
                    score += 0
                elif student_ans[i] == np_key[i]: # Đúng
                    score += 4
                else: # Sai
                    score -= 1
            all_scores.append(score)

        scores_np = np.array(all_scores)

        # In thống kê (Format theo mẫu Task 3)
        print(f"Mean (average) score: {np.mean(scores_np):.2f}")
        print(f"Highest score: {np.max(scores_np)}")
        print(f"Lowest score: {np.min(scores_np)}")
        print(f"Range of scores: {np.max(scores_np) - np.min(scores_np)}")
        
        # Tính Median (Trung vị)
        median = np.median(scores_np)
        print(f"Median score: {int(median) if median.is_integer() else median}")

        # Task 4: Tạo file kết quả [filename]_grades.txt
        output_filename = f"{base_name}_grades.txt"
        with open(output_filename, "w") as f_out:
            for s_id, s_score in zip(student_ids, all_scores):
                f_out.write(f"{s_id},{s_score}\n")
        
        # (Tùy chọn) In thông báo đã lưu file
        # print(f"Results saved to {output_filename}")

if __name__ == "__main__":
    grade_exams()