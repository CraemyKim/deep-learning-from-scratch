import numpy as np


def step_function(x):
    """계단 함수 (배열 입력 지원)"""
    return np.array(x > 0, dtype=int)


def sigmoid(x):
    """시그모이드 함수"""
    return 1 / (1 + np.exp(-x))


def ReLU(x):
    """ReLU 함수"""
    return np.maximum(0, x)


def identity_function(x):
    """항등 함수"""
    return x


def softmax(a):
    """소프트맥스 함수 (오버플로 방지 버전, 1차원 입력 기준)"""
    c = np.max(a)
    exp_a = np.exp(a - c)
    sum_exp_a = np.sum(exp_a)
    y = exp_a / sum_exp_a

    return y
