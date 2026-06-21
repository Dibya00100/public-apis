# -*- coding: utf-8 -*-

import sys
from typing import List


def error_message(line_number: int, message: str) -> str:
    line = line_number + 1
    return f'(L{line:03d}) {message}'


def check_value_in_options(line_num: int, value: str, valid_options: List[str], field_name: str) -> List[str]:
    err_msgs = []
    if value not in valid_options:
        err_msg = error_message(line_num, f'{value} is not a valid {field_name} option')
        err_msgs.append(err_msg)
    return err_msgs


def read_file_lines(filename: str) -> List[str]:
    with open(filename, mode='r', encoding='utf-8') as file:
        return list(line.rstrip() for line in file)


def read_file_content(filename: str) -> str:
    with open(filename, mode='r', encoding='utf-8') as file:
        return file.read()


def print_errors_and_exit(errors: List[str], header: str = '') -> None:
    if header:
        print(header)
    for error in errors:
        print(error)
    sys.exit(1)
