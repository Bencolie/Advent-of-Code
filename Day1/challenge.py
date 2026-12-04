import pandas as pd

def read_input(file_path) -> list:
    df = pd.read_csv(file_path, header=None)
    return df[0].tolist()

def count_occurrences(list: list) -> list:
    num_index = set(list) 
    count_dict = {}
    for index, num in enumerate(num_index):
         count_dict[index]=[num, list.count(num)]
    count_dict = {k: v for k, v in sorted(count_dict.items(), reverse=True, key=lambda item: item[1][1])}
    # Using * Operator to unpack the dictionary items into a list of tuples
    count_occurrences_list = [*count_dict.items()]
    return count_occurrences_list

def three_most_common(list: list) -> int:
    count_occurrences_list = count_occurrences(list)
    return count_occurrences_list[0][1][0] * count_occurrences_list[1][1][0] * count_occurrences_list[2][1][0]

def three_least_common(list: list) -> int:
    count_occurrences_list = count_occurrences(list)
    return count_occurrences_list[-1][1][0] * count_occurrences_list[-2][1][0] * count_occurrences_list[-3][1][0]    
    
def main():
    num_list = read_input('Day1/input.csv')
    three_most_common_result = three_most_common(num_list)
    three_least_common_result = three_least_common(num_list)
    print(f"The product of the three most common elements is: {three_most_common_result}")
    print(f"The product of the three least common elements is: {three_least_common_result}")

main()