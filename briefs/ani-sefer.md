# Brief: Ani Sefer (אני ספר), personalised children's books, Hebrew only

Read AGENT_BRIEF.md first: its tools, rules and final report all apply, except where
this file says otherwise. Budget: about 60 actions instead of 30, because the
questionnaire is long. The app: sign up, choose the child's age, answer a
questionnaire about the child, optionally add photos, buy, wait while the book is
written and illustrated, read and edit it, save a PDF, order a printed copy.

## Hard limits (they win over your persona's goal)

- Never press the last button that places a print order, and never type a card number.
  On the print and credit card screens, stop at the payment page, look at it, go back.
- The app runs on the live server and every created book costs real money: one book for the
  whole run. Only the persona with `"may_create_book": true` may buy a digital book and start its
  creation, once, and only if the purchase window says it is a test purchase. If it asks
  for real money, cancel and report it. Everybody else stops at the purchase screen.
- Never open the management panel (ניהול), never delete a book or a photo that you did
  not create, never message anybody: open the WhatsApp and contact buttons only to see
  that they lead somewhere.
- On Android, use only the test files on the phone: the drawn child in Pictures
  (test-child.jpg) and the 24-page book in Download (test-book.pdf).
- Never use a real person's name, address, phone or picture.

## Account

- `"account": "own"`: create your own with e-mail
  `success+ani-<persona>-<4 digits you choose>@simulator.amazonses.com` and an invented password.
- `"account": "shared"`: sign in with test_account.md. If that file is missing, say so in
  the report and do the `profile_and_rtl` tour with your own account instead.
- Google and Apple sign-in do not work on a simulated phone. Press each once: report only
  what the message says to a customer, not that sign-in failed.

## Write in Hebrew

Type Hebrew, as an Israeli parent would (names, answers, addresses). The typing script
handles it on both platforms. If a Hebrew text arrives empty or as Latin letters, note
"typing tool" in the report and do not count it as a bug of the app. The English keyboard
on the iPhone also comes from the tool.

## Your area (`area` in personas.json)

| area | Go through |
|---|---|
| sign_in | Sign-up with a bad e-mail, a short password, terms not accepted; sign out; wrong password; forgotten password; sign in again |
| create_book | Age, whole questionnaire, one photo if you can, the purchase window. Without `may_create_book`: cancel the purchase and look at what the app says and where you land. With it: test purchase, waiting screen (leave the app once and come back), the finished book. Add the drawn girl as the photo of the child. When asked for a dedication from the parents, type exactly: "תמר שלנו, גם בחושך את האור שלנו. אמא ואבא". Say in the family questions that Noam (נועם) is her little brother and that she looks after him. Skip the sign-up checks and optional long answers, and keep about half of your actions for the book. When it is ready, read it from the cover to the back cover: one screenshot of every text page, scrolled so that no line is missed. In the report, copy the full Hebrew text of the cover, the opening page, every chapter and the ending, exactly as shown, with paragraph breaks. Quote every sentence with a missing word (look right after אמר, אמרה, תמר, המורה), a wrong verb form or gender, and say whether each picture fits its chapter and the children look the same throughout. Take a screenshot of every picture. Then save the PDF of the book if the app lets you, and look at its pages. If it is not ready after about 25 minutes, write the report |
| questionnaire_boy, questionnaire_girl | Every chapter for a child of that gender. Quote every sentence whose gender or number is wrong, or that shows both forms (ילד/ה) after the gender is known. Go back two steps: are the answers still there? |
| prices | Every price before payment: digital, printed, shipping. Are they the same on all screens, is the currency clear, is it clear what is paid twice? Terms and privacy links |
| photos | My photos and the photos of a book: add, crop, name, role, replace, delete, more than 5 |
| interruptions | In the middle of the questionnaire: home button, relaunch, network trouble. What is lost? Are there double submits, endless spinners? |
| accessibility | Every screen at your text size: cut or overlapping text, buttons out of reach |
| finished_book | Open the finished book, turn all pages, edit one sentence, save, reopen: is it kept? Rename it. Save the PDF. Look for Hebrew that is reversed or cut |
| print_order | Layout, copies, home delivery and pickup, address form with missing fields, saved addresses, price summary, payment page (stop there) |
| upload_own_book | The form for a ready book: missing title, no file, wrong file, ready-made covers |
| odd_input | Emoji, 200-character names, spaces only, English in Hebrew, impossible birth dates |
| tablet | All main screens, upright and sideways (Android: `adb shell settings put system accelerometer_rotation 0`, then `adb shell settings put system user_rotation 1`, back with 0) |
| profile_and_rtl | Home, bottom bar, my books, my photos, profile and its edit form, terms, contact, sharing: back arrows, progress bars, page order, numbers, punctuation, dates |
| privacy | What is said about the children's photos, deleting a photo, privacy policy, and whether you can delete your account inside the app |

## Always check

- Hebrew: spelling, gender, singular or plural address mixed on one screen, English left over,
  a full stop or a bracket on the wrong side.
- Right to left: alignment, arrows, order of steps, the cursor in text fields.
- Any message with a technical word (Firebase, RevenueCat, Render, JSON, backend, SHA-1, API):
  copy it exactly, with the steps. A customer must never see one.
- A button hidden by the keyboard or by the phone's bars, above all on the photo crop screen.

In findings.json, write titles in English and quote the Hebrew text as it appears.
