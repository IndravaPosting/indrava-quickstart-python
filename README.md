# indrava-quickstart-python

Runnable Python starter for the [Indrava](https://indrava.net) API, built on the
[`indrava`](https://pypi.org/project/indrava/) package (standard library only, Python 3.11+):
list channels, schedule a post, upload media.

## Run

```sh
git clone https://github.com/IndravaPosting/indrava-quickstart-python
cd indrava-quickstart-python
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
export INDRAVA_API_KEY=...        # app.indrava.net > Developers > API keys

python channels.py                          # list connected channels
python upload.py photo.jpg                  # add a file to the media library
python schedule.py "Hello from the API"     # schedule a post for tomorrow
python schedule.py "With a picture" photo.jpg
```

`INDRAVA_BASE_URL` overrides `https://api.indrava.net`.

## Auth

Create an API key under **Developers** in the app. Scopes needed: `channels:read`,
`media:write` (upload), `posts:write` to save drafts, `posts:publish` to schedule or publish.
A key without `posts:publish` can only save drafts: change `"action": "schedule"` to `"draft"`.
Keep the key in the environment, never in code.

## Code

`common.py` creates the client; `channels.py`, `upload.py` and `schedule.py` are one task each.
Every API operation is a method: `posts.list` is `client.posts_list()`,
`analytics.overview` is `client.analytics_overview({...})`. Failures raise `IndravaError`
(`status`, `code`, `data`).

## More

- Docs: https://indrava.forumulate.com
- Other starters and recipes: [indrava-examples](https://github.com/IndravaPosting/indrava-examples)

MIT licensed.
