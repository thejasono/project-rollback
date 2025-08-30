import app as app_module



def test_quiz_route(monkeypatch):
    client = app_module.app.test_client()

    # ensure legacy path is removed in favor of /quiz
    assert client.get('/evaluation/quiz').status_code == 404

    resp = client.get('/quiz')
    assert resp.status_code == 200
    assert 'questions' in resp.get_json()


    # prevent writing to disk during test
    monkeypatch.setattr(app_module, 'record_quiz_result', lambda *args, **kwargs: None)

    payload = {
        'user_id': 'test',
        'answers': [
            {
                'question_id': 'volatility_metric',
                'selected_option': 'Standard deviation'
            }
        ]
    }
    resp_post = client.post('/quiz', json=payload)
    assert resp_post.status_code == 200
    data = resp_post.get_json()
    assert data['status'] == 'success'
    assert data['score'] == 1
