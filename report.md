# Campus Computer Lab Help Desk: Report

Zara Zubair, CMS ID 623578, CS-117

## 1. Design and why I chose it
- One static page with a numbered list: users can follow the steps in order, and it needs no database or login.
- A separate `style.css` keeps the appearance apart from the content.
- SQLite stores the records in one file and needs no database server.
- The estimator uses one `ask` function so every input is checked the same way.
- My own feature is a warning when the backup uses more than 80% of the storage.

## 2. 200 and 404 requests
![200 request](screenshots/200.png)

`index.html` returned 200: the server found the file and sent it.

![404 request](screenshots/404.png)

An HTTP 404 Not Found proves the server is actually up and running, it just couldn't find the specific page or file I asked for. If the server were down, there would be no status code, only a connection error.

## 3. Data cleaning decisions and query results
| Problem | Decision | Reason |
|---|---|---|
| Extra spaces | Removed | They make equal values look different |
| `desktop`, `LAPTOP`, `active` | Desktop, Laptop, Active | One spelling per value so queries match |
| D203 appears twice | Deleted the second row | Same ID, type and location, and the first row had all the information |
| Missing status | It was in the deleted row | We did not know its status |

| Question | Result |
|---|---|
| Which devices need repair? | D203 Printer (Lab A), D206 Desktop (Bilal) |
| Which devices are spare? | D205 Router |
| How many devices of each type? | Desktop 2, Laptop 2, Printer 1, Router 1 |

## 4. Program test cases
| Case | Input (files; sizes MB; storage GB; speed Mbps) | Predicted result | Actual result |
|---|---|---|---|
| Normal | 3; 200, 300, 500; 2; 20 | 1000 MB, 400 s | Fits, 1000.0 MB, 400.0 s |
| Invalid | 2; -5 then 100, 100; 1; 10 | -5 rejected and asked again; 200 MB, 160 s | -5 rejected; fits, 200.0 MB, 160.0 s |
| Low space | 1; 900; 1; 8 | Fits with low space warning, 900 s | Fits with low space warning, 900.0 MB, 900.0 s |

## 5. Cloud and virtual machine plan
| Item | Where | Service model | Reason |
|---|---|---|---|
| Working copy of records and code | Local | Not a hosted service | Fast to edit and run without internet |
| Backup copy of records (Google Drive) | Cloud | SaaS: ready-made storage, I manage only my files and sharing | Safe if my computer breaks, is stolen or loses data |
| Code and history (GitHub) | Cloud | SaaS: ready-made web software, I manage only my files, repositories and account | Tracks changes and allows review |
| Trying Linux tools | Virtual machine | Not a hosted service | Isolated, so tests do not risk my main system |

| Risk | How to reduce it |
|---|---|
| Sharing a file with edit access or a public link | View only, and only to invited email addresses |
| Someone guesses or steals my password | Strong unique password and two-factor authentication |
| Account locked or files deleted | Offline copy on a USB drive or file version history |

I shared a fictional file with view-only access and then removed the access.

![Shared as viewer](screenshots/share.png)

![Access removed](screenshots/removed.png)

## 6. Problem, solution and improvement
**Problem:** I could not save `lab.db` in my project folder. The path I copied came from a File Explorer search results window, and Windows could not open it.

**Solution:** I used "Copy as path" on `index.html`, pasted it into the file name box and changed the end to `lab.db`.

**Improvement:** The estimator stops with an error if text such as `abc` is typed. I would catch this and ask again.
