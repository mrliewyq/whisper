# Upload this model package before deploying Prompt v1.6.5

These are the actual model files, not a downloader. Both sizes are included.

## 1. Initialise your repository

Open https://github.com/mrliewyq/whisper . Upload the CONTENTS of `repository-files/` to the repository root and commit them to `main`. This creates the first commit if the repository is empty. These files are small enough for GitHub's normal browser upload.

## 2. Create the fixed model release

Open https://github.com/mrliewyq/whisper/releases/new .

- Create the tag **`whisper-v1`** on `main` (spelling and lowercase matter).
- Title: **Whisper models v1**.
- In the release attachment/binaries area, attach **every FILE inside `assets/`**. There are 21 files. Keep their filenames exactly as supplied. Attach the individual files; do NOT attach this ZIP instead of them.
- Publish the release. Do not leave it as a draft, because anonymous app users cannot download draft assets.

The large `.onnx` files go into the RELEASE ATTACHMENT area. Do not upload them using the repository's normal Add file interface, and do not put them in Prompt's `public/` folder. No Git LFS or GitHub Pages setup is required.

If available, enable GitHub's immutable-releases feature before publishing: create a draft, attach all files, then publish. Otherwise, leave this release and its assets unchanged. Future model upgrades must get a new tag and a deliberately updated Prompt build; never overwrite `whisper-v1`.

## 3. Check one public download

After publishing, open this address in a private/incognito browser window:

https://github.com/mrliewyq/whisper/releases/download/whisper-v1/tiny--config.json

It should download a JSON file, not show a sign-in page or 404. Check both decoder model links too:

https://github.com/mrliewyq/whisper/releases/download/whisper-v1/tiny--onnx--decoder_model_merged_quantized.onnx

https://github.com/mrliewyq/whisper/releases/download/whisper-v1/base--onnx--decoder_model_merged_quantized.onnx

## 4. Deploy the matching Prompt v1.6.5 code

Use the separate Prompt source ZIP. Keep `.npmrc` included. Existing Cloudflare build/deploy commands remain `npm run build` and `npx wrangler deploy`. No additional key, database or secret is needed.

Prompt proxies these public release downloads through its own fixed `/speech-models/whisper-v1/` route. Voice recordings are not sent to GitHub or Cloudflare for transcription. iOS/Android still default to automatic smaller-model preparation; laptops default to browser dictation.

## What is frozen?

`MODEL-MANIFEST.json` records the exact upstream revision, filename, size and SHA-256 of every model/config/tokenizer file. These model binaries are unchanged; only the release attachment filenames were flattened. Tiny and base use their own complete, matching configurations. All 16 model/config/tokenizer files are supplied, plus the release manifest, checksum list and licence notices.

The snapshot was downloaded from:

- Xenova/whisper-tiny.en revision `79fb389fc764e7c395bd330e9531d9d32ada7049`
- Xenova/whisper-base.en revision `95bf40a508535962c6483ead40270b2e32267508`

Binary downloads were checked against upstream LFS SHA-256 values and all supplied model file sizes were checked. `SHA256SUMS.txt` covers the release attachments other than itself. Optional verification: run `python repository-files/verify_models.py` from the extracted package. This reads local files only.

Prompt's runtime uses the fixed release mapping and checks exact response byte counts. The supplied verification script performs the full SHA-256 checks; the runtime does not hash entire weight files on Cloudflare, avoiding large buffering/CPU work. An immutable release is the strongest way to prevent accidental replacement.

A fixed model snapshot prevents upstream model changes from altering the supplied files. It cannot guarantee GitHub uptime, network access, microphone permissions, device memory or OS behaviour.
