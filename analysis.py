import pandas as pd


def 정제(df):
    df = df.copy()  # 원본은 그대로 두고 복사본으로 작업
    print("시작       ", len(df))

    # 1) 점수가 비어 있는 행 삭제
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거  ", len(df))

    # 2) 모든 열이 완전히 같은 행은 하나만 남김
    df = df.drop_duplicates()
    print("중복 제거   ", len(df))

    # 3) 반과 과목의 앞뒤 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()

    # 4) 점수가 0~100 밖인 행 삭제
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거", len(df))

    return df


def 수학만(df):
    # ① 필터링: 과목이 수학인 행만
    return df[df["과목"] == "수학"]


def 고득점_1반(df):
    # ① 응용: 1반이면서 90점 이상인 행만
    return df[(df["반"] == "1반") & (df["점수"] >= 90)]


def 반별평균(df):
    # ② 그룹화: 반으로 묶어 점수 평균 (반 이름이 키)
    return df.groupby("반")["점수"].mean().round(2)


def 과목반별평균(df):
    # ② 그룹화: 과목과 반 두 기준으로 묶어 점수 평균
    return df.groupby(["과목", "반"])["점수"].mean().round(2)


def 반별통계(df):
    # ③ 통계: 반별 개수 · 평균 · 중앙값 · 최댓값을 한 표로
    표 = df.groupby("반")["점수"].agg(["count", "mean", "median", "max"])
    표.columns = ["개수", "평균", "중앙값", "최댓값"]
    return 표.round(2)


if __name__ == "__main__":
    원본 = pd.read_csv("scores_2026.csv")
    df = 정제(원본)
    print()

    수학 = 수학만(df)
    print("수학만 남긴 행 수:", len(수학))
    print("1반 90점 이상 행 수:", len(고득점_1반(df)))
    print()

    print("[반별 평균]")
    print(반별평균(df))
    print()

    print("[과목 × 반 평균]")
    print(과목반별평균(df))
    print()

    print("[반별 통계]")
    print(반별통계(df))
    print()

    # 검증 ② 합계 일치 · 개수 일치
    print("그룹 합의 합:", df.groupby("반")["점수"].sum().sum(), "/ 전체 합:", df["점수"].sum())
    print("그룹 개수의 합:", df.groupby("반")["점수"].count().sum(), "/ 전체 행 수:", len(df))

    # 검증 ④ 스팟 체크: 1반 수학
    한칸 = df[(df["반"] == "1반") & (df["과목"] == "수학")]["점수"]
    print("1반 수학 점수:", list(한칸), "→ 합", 한칸.sum(), "/", len(한칸), "=", 한칸.mean())
