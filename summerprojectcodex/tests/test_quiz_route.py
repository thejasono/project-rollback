import app as app_module


def test_quiz_alias_route(monkeypatch):
    client = app_module.app.test_client()

    resp_eval = client.get('/evaluation/quiz')
    resp_alias = client.get('/quiz')

    assert resp_eval.status_code == 200
    assert resp_alias.status_code == 200
    assert resp_eval.get_json() == resp_alias.get_json()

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
