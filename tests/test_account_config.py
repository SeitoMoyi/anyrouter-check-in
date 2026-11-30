import json

from utils.config import load_accounts_config


def _load(monkeypatch, accounts):
	monkeypatch.setenv('ANYROUTER_ACCOUNTS', json.dumps(accounts))
	return load_accounts_config()


def test_access_token_account_needs_no_cookies_or_api_user(monkeypatch):
	accounts = _load(monkeypatch, [{'name': 'AnyRouter', 'provider': 'anyrouter', 'access_token': ' nap_abc '}])
	assert accounts is not None
	assert accounts[0].access_token == 'nap_abc'
	assert accounts[0].has_access_token()


def test_cookie_account_still_requires_api_user(monkeypatch):
	assert _load(monkeypatch, [{'cookies': {'session': 'x'}}]) is None


def test_cookie_account_without_token_is_unchanged(monkeypatch):
	accounts = _load(monkeypatch, [{'cookies': {'session': 'x'}, 'api_user': '1'}])
	assert accounts is not None
	assert accounts[0].access_token is None
	assert not accounts[0].has_access_token()


def test_blank_access_token_does_not_count_as_credentials(monkeypatch):
	assert _load(monkeypatch, [{'access_token': '   '}]) is None


def test_builtin_anyrouter_uses_new_checkin_endpoint(monkeypatch):
	from utils.config import AppConfig

	monkeypatch.delenv('PROVIDERS', raising=False)
	assert AppConfig.load_from_env().get_provider('anyrouter').sign_in_path == '/api/user/checkin'
