from models import Exercise, RecommendationRequest, RecommendationResponse


EXERCISES = [
    # 집 - 가슴/삼두
    {"name": "푸시업", "focus": "가슴/삼두", "location": "집", "equipment_type": "비머신", "wrist_load": True, "tip": "몸을 일직선으로 유지하며 가슴을 바닥 쪽으로 내리세요."},
    {"name": "클로즈 그립 푸시업", "focus": "가슴/삼두", "location": "집", "equipment_type": "비머신", "wrist_load": True, "tip": "팔꿈치를 몸통 가까이 붙여 삼두에 집중하세요."},
    {"name": "체어 딥스", "focus": "가슴/삼두", "location": "집", "equipment_type": "비머신", "wrist_load": True, "tip": "안정된 의자를 사용하고 어깨가 과하게 내려가지 않게 하세요."},
    {"name": "물병 플로어 플라이", "focus": "가슴/삼두", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "바닥에 누워 팔꿈치를 살짝 굽힌 채 가슴 위로 모으세요."},
    # 집 - 등/이두
    {"name": "풀업", "focus": "등/이두", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "반동을 줄이고 가슴을 바 쪽으로 당기세요."},
    {"name": "물병 벤트오버 로우", "focus": "등/이두", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "등을 곧게 유지하고 팔꿈치를 뒤로 당기세요."},
    {"name": "물병 컬", "focus": "등/이두", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "팔꿈치를 고정하고 반동 없이 들어 올리세요."},
    # 집 - 어깨
    {"name": "물병 레터럴 레이즈", "focus": "어깨", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "어깨 높이까지만 천천히 들어 올리세요."},
    {"name": "물병 벤트오버 레터럴 레이즈", "focus": "어깨", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "상체를 숙이고 후면 어깨 힘으로 팔을 벌리세요."},
    {"name": "파이크 푸시업", "focus": "어깨", "location": "집", "equipment_type": "비머신", "wrist_load": True, "tip": "엉덩이를 높이고 머리를 바닥 쪽으로 천천히 내리세요."},
    # 집 - 하체
    {"name": "스쿼트", "focus": "하체", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "무릎과 발끝 방향을 맞추세요."},
    {"name": "런지", "focus": "하체", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "앞발 전체로 바닥을 밀며 올라오세요."},
    {"name": "힙 브리지", "focus": "하체", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "허리보다 엉덩이 힘으로 올라오세요."},
    {"name": "카프 레이즈", "focus": "하체", "location": "집", "equipment_type": "비머신", "wrist_load": False, "tip": "발뒤꿈치를 끝까지 올린 뒤 천천히 내리세요."},

    # 헬스장 - 가슴/삼두
    {"name": "벤치프레스", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "손목을 곧게 세우고 견갑골을 벤치에 고정하세요."},
    {"name": "스미스머신 인클라인 벤치프레스", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "머신", "wrist_load": True, "tip": "바를 윗가슴 방향으로 천천히 내리세요."},
    {"name": "딥스", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "상체를 살짝 숙이고 팔꿈치를 과하게 벌리지 마세요."},
    {"name": "푸시업", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "몸을 일직선으로 유지하며 가슴을 바닥 쪽으로 내리세요."},
    {"name": "펙덱 플라이 머신", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "가슴을 편 상태에서 양팔을 부드럽게 모으세요."},
    {"name": "케이블 푸시다운", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "팔꿈치를 옆구리에 고정하고 아래로 밀어내세요."},
    {"name": "이지바 라잉 트라이셉 익스텐션", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "팔꿈치 위치를 유지하고 삼두 힘으로 바를 펴세요."},
    {"name": "케이블 오버헤드 트라이셉 익스텐션", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "팔꿈치를 머리 옆에 고정하고 팔을 펴세요."},
    {"name": "덤벨 인클라인 벤치프레스", "focus": "가슴/삼두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "덤벨을 윗가슴 옆으로 내린 뒤 수직으로 밀어 올리세요."},

    # 헬스장 - 등/이두
    {"name": "풀업", "focus": "등/이두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": False, "tip": "반동을 줄이고 가슴을 바 쪽으로 당기세요."},
    {"name": "시티드 케이블 로우", "focus": "등/이두", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "가슴을 펴고 팔꿈치를 몸통 뒤로 당기세요."},
    {"name": "케이블 암풀다운", "focus": "등/이두", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "팔을 편 상태로 광배근 힘을 이용해 바를 내리세요."},
    {"name": "랫풀다운", "focus": "등/이두", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "바를 쇄골 방향으로 당기며 등을 모으세요."},
    {"name": "데드리프트", "focus": "등/이두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "등을 곧게 유지하고 엉덩이와 다리 힘으로 들어 올리세요."},
    {"name": "바벨 로우", "focus": "등/이두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "상체 각도를 유지하며 바를 배꼽 쪽으로 당기세요."},
    {"name": "바벨 컬", "focus": "등/이두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "팔꿈치를 고정하고 반동 없이 바를 들어 올리세요."},
    {"name": "덤벨 컬", "focus": "등/이두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "손바닥을 위로 향하게 돌리며 덤벨을 들어 올리세요."},
    {"name": "원암 덤벨 로우", "focus": "등/이두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "허리를 곧게 유지하고 덤벨을 골반 방향으로 당기세요."},
    {"name": "해머 컬", "focus": "등/이두", "location": "헬스장", "equipment_type": "비머신", "wrist_load": False, "tip": "손바닥이 서로 마주보게 유지하며 들어 올리세요."},

    # 헬스장 - 어깨
    {"name": "덤벨 레터럴 레이즈", "focus": "어깨", "location": "헬스장", "equipment_type": "비머신", "wrist_load": False, "tip": "반동 없이 어깨 높이까지만 들어 올리세요."},
    {"name": "페이스 풀", "focus": "어깨", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "로프를 얼굴 쪽으로 당기며 팔꿈치를 벌리세요."},
    {"name": "벤트오버 덤벨 레터럴 레이즈", "focus": "어깨", "location": "헬스장", "equipment_type": "비머신", "wrist_load": False, "tip": "상체를 숙이고 후면 어깨 힘으로 팔을 벌리세요."},
    {"name": "오버헤드 프레스", "focus": "어깨", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "복부에 힘을 주고 바를 머리 위로 밀어 올리세요."},
    {"name": "케이블 익스터널 로테이션", "focus": "어깨", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "팔꿈치를 몸통에 고정하고 팔을 바깥쪽으로 회전하세요."},
    {"name": "머신 숄더 프레스", "focus": "어깨", "location": "헬스장", "equipment_type": "머신", "wrist_load": True, "tip": "허리를 등받이에 붙이고 손잡이를 위로 밀어 올리세요."},

    # 헬스장 - 하체
    {"name": "스쿼트", "focus": "하체", "location": "헬스장", "equipment_type": "비머신", "wrist_load": False, "tip": "가슴을 펴고 무릎과 발끝 방향을 맞추세요."},
    {"name": "레그 프레스", "focus": "하체", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "무릎을 완전히 잠그지 마세요."},
    {"name": "레그 컬", "focus": "하체", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "반동 없이 뒤 허벅지 힘으로 당기세요."},
    {"name": "레그 익스텐션", "focus": "하체", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "무게를 천천히 올리고 내리세요."},
    {"name": "핵 스쿼트", "focus": "하체", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "등을 패드에 붙이고 발 전체로 밀어 올리세요."},
    {"name": "루마니안 데드리프트", "focus": "하체", "location": "헬스장", "equipment_type": "비머신", "wrist_load": True, "tip": "엉덩이를 뒤로 보내며 햄스트링의 긴장을 유지하세요."},
    {"name": "힙 쓰러스트", "focus": "하체", "location": "헬스장", "equipment_type": "비머신", "wrist_load": False, "tip": "턱을 당기고 엉덩이 힘으로 골반을 들어 올리세요."},
    {"name": "스탠딩 카프 레이즈 머신", "focus": "하체", "location": "헬스장", "equipment_type": "머신", "wrist_load": False, "tip": "발뒤꿈치를 충분히 내렸다가 끝까지 올리세요."},
]


def create_recommendation(req: RecommendationRequest) -> RecommendationResponse:
    candidates = [
        exercise
        for exercise in EXERCISES
        if exercise["focus"] == req.focus
        and exercise["location"] == req.location
        and (not req.wrist_discomfort or not exercise["wrist_load"])
    ]

    if req.location == "헬스장":
        machine = [exercise for exercise in candidates if exercise["equipment_type"] == "머신"]
        non_machine = [exercise for exercise in candidates if exercise["equipment_type"] == "비머신"]
        chosen = machine[:2] + non_machine[:2]

        # 한 종류가 부족하면 남은 운동으로 최대 4개까지 채웁니다.
        if len(chosen) < 4:
            chosen_ids = {id(exercise) for exercise in chosen}
            remaining = [exercise for exercise in candidates if id(exercise) not in chosen_ids]
            chosen.extend(remaining[: 4 - len(chosen)])
    else:
        chosen = candidates[:4]

    is_weight_loss = req.goal == "체중 감량"
    sets = 3 if is_weight_loss else 4
    set_unit = "라운드" if is_weight_loss else "세트"
    rest = 30 if is_weight_loss else 90
    intensity = "중간 - 심박수 유지" if is_weight_loss else "중상 - 근력 자극 중심"
    method = (
        "모든 운동을 연속으로 수행한 뒤 휴식하는 순환 운동 방식"
        if is_weight_loss
        else "한 운동의 세트를 모두 마친 뒤 다음 운동으로 넘어가는 일반 세트 방식"
    )
    load_guide = (
        "가벼운 또는 중간 중량: 15–20회를 안정적인 자세로 수행할 수 있는 무게"
        if is_weight_loss
        else "중간 또는 무거운 중량: 8–12회에서 마지막 2–3회가 어렵게 느껴지는 무게"
    )

    def reps_for(exercise_name: str) -> str:
        if exercise_name == "플랭크":
            return "40초" if is_weight_loss else "30–45초"
        if exercise_name in {"풀업", "딥스"}:
            return "8–12회" if is_weight_loss else "6–10회"
        return "15–20회" if is_weight_loss else "8–12회"

    exercises = [
        Exercise(
            name=item["name"],
            equipment_type=item["equipment_type"],
            sets=sets,
            set_unit=set_unit,
            reps=reps_for(item["name"]),
            rest_seconds=rest,
            tip=item["tip"],
        )
        for item in chosen
    ]

    wrist_text = "손목 부담이 큰 운동을 제외하고 " if req.wrist_discomfort else ""
    return RecommendationResponse(
        session_name=f"{req.location}에서 하는 {req.goal} {req.focus} 운동",
        reason=f"{wrist_text}{req.goal}에 적합한 {req.focus} 운동만 골랐습니다.",
        method=method,
        load_guide=load_guide,
        intensity=intensity,
        exercises=exercises,
    )
