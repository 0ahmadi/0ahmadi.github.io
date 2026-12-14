# Blog

How to add a new post:

1. Create `blog/posts/<slug>.md`. The file name is the URL: `blog/posts/my-first-post.md` -> `/#blog/my-first-post`
   (use only letters, digits, `-` and `_`).
2. Start the file with this header:

   ```
   ---
   title: My post title
   date: 2026-12-13
   summary: One sentence shown on the blog page.
   tags: [neuroscience, python]
   ---
   ```

   Optional lines: `dir: rtl` (right-to-left, e.g. Persian posts), `draft: true` (hidden from the list; the direct link still works, good for previews).
3. Write the post in Markdown (see `blog/posts/hello-blog.md` for every feature).
4. Commit and push. The GitHub Action rebuilds `blog/posts.json` by itself.

## Writing cheat sheet

| What | How |
| --- | --- |
| Image | `![alt text](assets/blog/photo.png "optional caption")` (put the file in `assets/blog/`) |
| Image with a size | `<img src="assets/blog/photo.png" width="300">` |
| Code box | three backticks + language name (`python`, `bash`, `cpp`, `latex`, `verilog`, ...) |
| Inline math | `$x^2$` or `\(x^2\)` |
| Big formula | `$$ ... $$` or `\[ ... \]` |

Notes:

- Do not use `[text](#something)` links inside a post: the `#` part is used by the site for navigation.
- A dollar sign followed by a digit (like `$5`) is treated as money, not math.
- To preview on your computer, run `python3 blog/build_index.py` and then `python3 -m http.server` in the repo root
  and open http://localhost:8000 (opening `index.html` by double-click does not work, because browsers block file loading).

## Files

- `blog.js`, `blog.css`: the blog itself
- `build_index.py`: creates `posts.json` from the posts' headers
- `vendor/`: self-hosted libraries (marked, highlight.js, KaTeX), loaded only when a post is opened
