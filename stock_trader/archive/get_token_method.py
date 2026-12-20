    def _get_access_token(self, max_retries=5):
        url = f"{self.config.base_url}/oauth2/token"
        print(f"🌟 [DEBUG] Requesting token from {url}")
        sys.stdout.flush()
        body = {
            "grant_type": "client_credentials",
            "appkey": self.config.app_key,
            "secretkey": self.config.app_secret,
        }

        delay = 1  # 시작 대기 시간 (초)
        for i in range(max_retries):
            try:
                res = requests.post(url, json=body, timeout=15)
                print(f"🌟 [DEBUG] Token response status: {res.status_code}")
                sys.stdout.flush()
                if res.status_code == 200:
                    res_json = res.json()
                    if "token" in res_json:
                        logging.info(f"✅ [{self.config.mode}] 키움 API 토큰 발급 성공")
                        return res_json["token"]
                elif res.status_code == 429:
                    logging.warning(
                        f"⚠️ 레이트 리밋(429) 감지! {delay}초 후 다시 시도합니다... ({i+1}/{max_retries})"
                    )
                    time.sleep(delay)
                    delay *= 2
                else:
                    try:
                        res_json = res.json()
                        err_code = res_json.get("return_code") or res_json.get("error_code")
                        err_msg = get_error_message(err_code, res_json.get("message") or res.text)
                        logging.error(
                            f"❌ 토큰 발급 실패 (Status {res.status_code}, Code {err_code}): {err_msg}"
                        )
                    except Exception:
                        logging.error(
                            f"❌ 토큰 발급 실패 (Status {res.status_code}): {res.text}"
                        )
                    break
            except Exception as e:
                logging.error(f"❌ 토큰 발급 중 예외 발생: {e}")
                time.sleep(delay)
                delay *= 2

        return None
