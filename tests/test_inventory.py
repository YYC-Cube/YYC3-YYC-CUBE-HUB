#!/usr/bin/env python3
"""YYC³ Cube Hub · scripts/inventory.py 单元测试（标准库 unittest，不联网）。"""

import importlib.util
import pathlib
import unittest
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("inventory", ROOT / "scripts" / "inventory.py")
inventory = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(inventory)


def make_doc(extra_repo=None):
    repos = [
        {
            "org": "YYC-Cube",
            "name": "Demo-One",
            "fullName": "YYC-Cube/Demo-One",
            "description": "demo",
            "url": "https://github.com/YYC-Cube/Demo-One",
            "stars": 3,
            "forks": 1,
            "language": "Python",
            "archived": False,
            "private": False,
            "createdAt": "2026-12-01T00:00:00Z",
            "pushedAt": "2026-12-20T12:00:00Z",
            "updatedAt": "2026-12-20T12:00:00Z",
            "defaultBranch": "main",
            "pages": {"enabled": True, "status": "built", "url": "https://demo.yyc3.top/", "cname": "demo.yyc3.top"},
        },
        {
            "org": "YanYuCloudCube",
            "name": "Demo-Two",
            "fullName": "YanYuCloudCube/Demo-Two",
            "description": "",
            "url": "https://github.com/YanYuCloudCube/Demo-Two",
            "stars": 0,
            "forks": 0,
            "language": "",
            "archived": True,
            "private": False,
            "createdAt": "2026-12-01T00:00:00Z",
            "pushedAt": "",
            "updatedAt": "2026-12-20T12:00:00Z",
            "defaultBranch": "main",
            "pages": {"enabled": False},
        },
    ]
    if extra_repo:
        repos.append(extra_repo)
    return {
        "generatedAt": "2026-12-25T03:23:00Z",
        "previousGeneratedAt": "2026-12-18T03:23:00Z",
        "orgs": ["YYC-Cube", "YanYuCloudCube"],
        "total": len(repos),
        "byOrg": {"YYC-Cube": sum(1 for r in repos if r["org"] == "YYC-Cube"), "YanYuCloudCube": sum(1 for r in repos if r["org"] == "YanYuCloudCube")},
        "repos": repos,
    }


class TestUrlGuard(unittest.TestCase):
    def test_accepts_github_api_https(self):
        inventory._assert_safe_url("https://api.github.com/users/YYC-Cube/repos?per_page=100")

    def test_rejects_http(self):
        with self.assertRaises(ValueError):
            inventory._assert_safe_url("http://api.github.com/users/YYC-Cube")

    def test_rejects_other_host(self):
        with self.assertRaises(ValueError):
            inventory._assert_safe_url("https://evil.example.com/api")

    def test_rejects_lookalike_host(self):
        with self.assertRaises(ValueError):
            inventory._assert_safe_url("https://api.github.com.evil.example/repos")


class TestParseLink(unittest.TestCase):
    def test_extracts_next(self):
        header = '<https://api.github.com/users/YYC-Cube/repos?page=2>; rel="next", <https://api.github.com/users/YYC-Cube/repos?page=9>; rel="last"'
        self.assertEqual(inventory._parse_link(header), {"next": "https://api.github.com/users/YYC-Cube/repos?page=2"})

    def test_empty_or_no_next(self):
        self.assertEqual(inventory._parse_link(""), {})
        self.assertEqual(inventory._parse_link('<https://api.github.com/x>; rel="first"'), {})


class TestDiffRepos(unittest.TestCase):
    def test_added_removed_archived_unarchived(self):
        prev = [
            {"fullName": "a/1", "archived": False},
            {"fullName": "a/2", "archived": True},
            {"fullName": "a/3", "archived": True},
        ]
        curr = [
            {"fullName": "a/2", "archived": False},
            {"fullName": "a/3", "archived": True},
            {"fullName": "a/4", "archived": False},
        ]
        # a/3 保持归档；a/1 移除；a/4 新增；a/2 取消归档
        diff = inventory.diff_repos(prev, curr)
        self.assertEqual(diff["added"], ["a/4"])
        self.assertEqual(diff["removed"], ["a/1"])
        self.assertEqual(diff["archived"], [])
        self.assertEqual(diff["unarchived"], ["a/2"])

    def test_archived_transition(self):
        prev = [{"fullName": "a/1", "archived": False}]
        curr = [{"fullName": "a/1", "archived": True}]
        self.assertEqual(inventory.diff_repos(prev, curr)["archived"], ["a/1"])

    def test_no_change(self):
        prev = [{"fullName": "a/1", "archived": False}]
        curr = [{"fullName": "a/1", "archived": False}]
        self.assertEqual(inventory.diff_repos(prev, curr), {"added": [], "removed": [], "archived": [], "unarchived": []})


class TestPagesInfo(unittest.TestCase):
    def test_disabled_when_404(self):
        with mock.patch.object(inventory, "api_get", return_value=(None, {})):
            self.assertEqual(inventory.pages_info("a/b", "tok"), {"enabled": False})

    def test_enabled_fields(self):
        payload = {"status": "built", "html_url": "https://x.yyc3.top/", "cname": "x.yyc3.top"}
        with mock.patch.object(inventory, "api_get", return_value=(payload, {})):
            self.assertEqual(
                inventory.pages_info("a/b", "tok"),
                {"enabled": True, "status": "built", "url": "https://x.yyc3.top/", "cname": "x.yyc3.top"},
            )


class TestRenderInventory(unittest.TestCase):
    def test_frontmatter_and_rows(self):
        doc = make_doc()
        out = inventory.render_inventory_md(doc, {"added": ["a/4"], "removed": [], "archived": [], "unarchived": []})
        self.assertTrue(out.startswith("---\nfile: repo-inventory.md\n"))
        self.assertIn("title: YYC³ Cube Hub 仓库总览", out)
        self.assertIn("updated: 2026-12-25", out)
        self.assertIn("**仓库总数**：2（YYC-Cube 1 + YanYuCloudCube 1）", out)
        self.assertIn("**新增**（1）：a/4", out)
        self.assertIn("| [Demo-One](https://github.com/YYC-Cube/Demo-One) | YYC-Cube | 3 | Python | 2026-12-20 | [demo.yyc3.top](https://demo.yyc3.top/) |  |", out)
        self.assertIn("| [Demo-Two](https://github.com/YanYuCloudCube/Demo-Two) | YanYuCloudCube | 0 | — | — | — | ✅ |", out)
        self.assertIn("```bash", out)
        self.assertIn("© 2026 YanYuCloudCube™（YYC³）", out)

    def test_no_changes_and_building_pages(self):
        doc = make_doc()
        doc["repos"][0]["pages"]["status"] = "building"
        out = inventory.render_inventory_md(doc, {"added": [], "removed": [], "archived": [], "unarchived": []})
        self.assertIn("- 无变更", out)
        self.assertIn("（building）", out)

    def test_no_pages_url_uses_cname(self):
        doc = make_doc()
        doc["repos"][0]["pages"] = {"enabled": True, "status": "built", "url": "", "cname": "cname.yyc3.top"}
        out = inventory.render_inventory_md(doc, {"added": [], "removed": [], "archived": [], "unarchived": []})
        self.assertIn("| cname.yyc3.top |", out)


class TestListOrgRepos(unittest.TestCase):
    def test_user_account_pagination(self):
        inventory._ACCOUNT_TYPE.clear()
        page1 = ([{"name": "r1"}], {"next": "https://api.github.com/users/YYC-Cube/repos?page=2"})
        page2 = ([{"name": "r2"}], {})
        calls = []

        # 第一次调用取 /users/YYC-Cube 判断账号类型
        def fake_get2(url, token):
            calls.append(url)
            if url == "https://api.github.com/users/YYC-Cube":
                return ({"type": "User"}, {})
            if "page=2" in url:
                return page2
            return page1

        with mock.patch.object(inventory, "api_get", side_effect=fake_get2):
            repos = inventory.list_org_repos("YYC-Cube", "tok")
        self.assertEqual([r["name"] for r in repos], ["r1", "r2"])
        self.assertEqual(calls[0], "https://api.github.com/users/YYC-Cube")
        self.assertIn("users/YYC-Cube/repos", calls[1])

    def test_org_account_path(self):
        inventory._ACCOUNT_TYPE.clear()
        with mock.patch.object(inventory, "api_get", side_effect=[({"type": "Organization"}, {}), ([], {})]) as m:
            self.assertEqual(inventory.list_org_repos("SomeOrg", "tok"), [])
        self.assertEqual(m.call_args_list[1][0][0], "https://api.github.com/orgs/SomeOrg/repos?per_page=100&type=owner")


class _FakeResp:
    def __init__(self, payload, link=""):
        self._payload = payload
        self.headers = {"Link": link}

    def read(self):
        import json
        return json.dumps(self._payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


class TestApiGet(unittest.TestCase):
    def test_success(self):
        resp = _FakeResp([{"name": "x"}], '<https://api.github.com/x?page=2>; rel="next"')
        with mock.patch.object(inventory.urllib.request, "urlopen", return_value=resp) as m:
            payload, links = inventory.api_get("https://api.github.com/users/YYC-Cube/repos", "tok")
        self.assertEqual(payload, [{"name": "x"}])
        self.assertEqual(links, {"next": "https://api.github.com/x?page=2"})
        req = m.call_args[0][0]
        self.assertEqual(req.full_url, "https://api.github.com/users/YYC-Cube/repos")
        self.assertEqual(req.get_header("Authorization"), "Bearer tok")

    def test_404_returns_none(self):
        import urllib.error
        err = urllib.error.HTTPError("https://api.github.com/x", 404, "Not Found", hdrs=None, fp=None)
        with mock.patch.object(inventory.urllib.request, "urlopen", side_effect=err):
            self.assertEqual(inventory.api_get("https://api.github.com/x", "tok"), (None, {}))

    def test_other_http_error_raises(self):
        import urllib.error
        err = urllib.error.HTTPError("https://api.github.com/x", 500, "Server Error", hdrs=None, fp=None)
        with mock.patch.object(inventory.urllib.request, "urlopen", side_effect=err):
            with self.assertRaises(urllib.error.HTTPError):
                inventory.api_get("https://api.github.com/x", "tok")


class TestInventory(unittest.TestCase):
    def test_inventory_builds_entries(self):
        raw_repo = {
            "name": "Demo",
            "full_name": "YYC-Cube/Demo",
            "description": "  desc  ",
            "html_url": "https://github.com/YYC-Cube/Demo",
            "stargazers_count": 2,
            "forks_count": 1,
            "language": "Python",
            "archived": False,
            "private": False,
            "created_at": "2026-01-01T00:00:00Z",
            "pushed_at": "2026-12-20T00:00:00Z",
            "updated_at": "2026-12-21T00:00:00Z",
            "default_branch": "main",
            "has_pages": True,
        }
        no_pages = dict(raw_repo, name="Demo2", full_name="YYC-Cube/Demo2", has_pages=False, description=None, language=None)
        with mock.patch.object(inventory, "list_org_repos", side_effect=[[raw_repo, no_pages], []]), \
                mock.patch.object(inventory, "pages_info", return_value={"enabled": True, "status": "built", "url": "https://d/", "cname": "d.yyc3.top"}):
            out = inventory.inventory("tok")
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0]["description"], "desc")
        self.assertEqual(out[0]["pages"]["cname"], "d.yyc3.top")
        self.assertEqual(out[1]["description"], "")
        self.assertEqual(out[1]["language"], "")
        self.assertEqual(out[1]["pages"], {"enabled": False})


class TestMain(unittest.TestCase):
    def test_main_writes_files(self):
        import tempfile
        doc_inv = make_doc()["repos"]
        with tempfile.TemporaryDirectory() as td:
            td_path = pathlib.Path(td)
            data_file = td_path / "data" / "repos.json"
            inv_file = td_path / "docs" / "reference" / "repo-inventory.md"
            with mock.patch.object(inventory, "inventory", return_value=doc_inv), \
                    mock.patch.object(inventory, "DATA_DIR", data_file.parent), \
                    mock.patch.object(inventory, "DATA_FILE", data_file), \
                    mock.patch.object(inventory, "INVENTORY_FILE", inv_file), \
                    mock.patch.object(inventory, "ROOT", td_path), \
                    mock.patch.object(inventory, "load_previous", return_value=([], "")), \
                    mock.patch.dict(inventory.os.environ, {"GITHUB_TOKEN": "tok"}), \
                    mock.patch.object(inventory.sys, "argv", ["inventory.py"]):
                rc = inventory.main()
                self.assertEqual(rc, 0)
                self.assertTrue(data_file.exists())
                self.assertTrue(inv_file.exists())
                self.assertIn("Demo-One", inv_file.read_text(encoding="utf-8"))
                self.assertIn("**新增**（2）", inv_file.read_text(encoding="utf-8"))
                # --check 相同则 0
                with mock.patch.object(inventory.sys, "argv", ["inventory.py", "--check"]):
                    self.assertEqual(inventory.main(), 0)
                # --check 不同则 1
                changed = [dict(r, stars=99) for r in doc_inv]
                with mock.patch.object(inventory, "inventory", return_value=changed), \
                        mock.patch.object(inventory.sys, "argv", ["inventory.py", "--check"]):
                    self.assertEqual(inventory.main(), 1)

    def test_main_requires_token(self):
        with mock.patch.dict(inventory.os.environ, {"GITHUB_TOKEN": "", "GH_TOKEN": ""}):
            with mock.patch.object(inventory.sys, "argv", ["inventory.py"]):
                self.assertEqual(inventory.main(), 2)


if __name__ == "__main__":
    unittest.main()
