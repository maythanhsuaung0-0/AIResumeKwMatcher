from sklearn.metrics.pairwise import cosine_similarity


def vectorize_text(text, vectorizer):
    text_list = [text]
    # vectorize
    vector_list = vectorizer.fit_transform(text_list)
    # taking notes of words to be able to match again
    feature_names = vectorizer.get_feature_names_out()
    dense_vector = vector_list.toarray()
    return vector_list, feature_names, dense_vector


def keyword_analysis(text, jd, vectorizer, top_n=10):
    # for resume
    vector_list, feature_names, dense_vector = vectorize_text(text,
                                                              jd, vectorizer)
    # dense vector comes with 2 dimensions
    # as we will only pass one document at a time
    rsm_vector = vector_list[0]
    jd_vector = vector_list[1]
    score = cosine_similarity(rsm_vector, jd_vector)
    # to find missing kws, find non-zero in JD but zero in rsm
    dense_rsm = rsm_vector.toarray()[0]
    dense_jd = jd_vector.toarray()[0]
    match_kws = []
    missing_kws = []
    for i, feature in enumerate(feature_names):
        rsm_score = dense_rsm[i]
        jd_score = dense_jd[i]
        if jd_score > 0 and rsm_score > 0:
            match_kws.append((feature, jd_score, rsm_score))
        elif jd_score > 0 and rsm_score == 0:
            missing_kws.append(feature)
    missing_kws.sort(key=lambda item: item[1], reverse=True)
    print("===")
    print(score)
    print(missing_kws)
    matched_score = score * 100
    return matched_score
