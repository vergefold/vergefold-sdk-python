# Reference
## Auth
<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_confirm_email</a>(...) -> EmailConfirmationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes the email address an admin set for your account the one it uses, with the token from the link sent to that address. Until this is called the account keeps its old address, and password and multi-factor resets go there. No sign-in is required: the token is the proof. An invalid, expired or used-up token is 403.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_confirm_email(
    token="token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_forgot_password</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Emails a password reset link when the address belongs to a user of the workspace named by `slug` who signs in with a password. It always returns 202, whether or not the email matches anyone. Users who sign in through an identity provider (SSO) get no link. No sign-in is required.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_forgot_password(
    email="email",
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` — Email the user typed on the forgot-password page. Used as the canonical lookup key against the workspace's user list. The response is identical whether the email matches or not (anti-enumeration). At most 254 characters.
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — Workspace slug the user is signing in to. The endpoint runs against the apex (no auth, no subdomain context), so the slug has to ride in the request body. 1 to 63 letters, digits or hyphens.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_mfa_lookup</a>(...) -> MfaFactorsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the second factors recorded for your account: an authenticator app and any passkeys or security keys. Send an access token from a password sign-in made in the last 10 minutes, plus your own signed-in session, or the token from your emailed set-up link while you have no factor yet. A password alone never adds a factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_mfa_lookup(
    access_token="access_token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `MfaStepUpRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_mfa_totp_associate</a>(...) -> TotpAssociationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the secret to add to an authenticator app. Finish by sending a code from the app to `POST /account/mfa/totp-enrollments`. Send an access token from a password sign-in made in the last 10 minutes, plus your own signed-in session, or the token from your emailed set-up link while you have no factor yet. A password alone never adds a factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_mfa_totp_associate(
    access_token="access_token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `MfaStepUpRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_mfa_totp_enroll</a>(...) -> MfaFactorsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks a code from your authenticator app, turns the app on as a sign-in factor, and returns your factors. Send an access token from a password sign-in made in the last 10 minutes, plus your own signed-in session, or the token from your emailed set-up link while you have no factor yet. A password alone never adds a factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_mfa_totp_enroll(
    access_token="access_token",
    code="code",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**access_token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**code:** `str` — The six-digit code the authenticator app shows for the associated secret.
    
</dd>
</dl>

<dl>
<dd>

**setup_token:** `typing.Optional[str]` — As [`MfaStepUpRequest::setup_token`].
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_mfa_totp_remove</a>(...) -> MfaFactorsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns your authenticator app off as a sign-in factor and returns your remaining factors. Send an access token from a password sign-in made in the last 10 minutes, plus your own signed-in session, or the token from your emailed set-up link while you have no factor yet. A password alone never adds a factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_mfa_totp_remove(
    access_token="access_token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `MfaStepUpRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_mfa_webauthn_remove</a>(...) -> MfaFactorsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes one of your passkeys or security keys and returns your remaining factors. Send an access token from a password sign-in made in the last 10 minutes, plus your own signed-in session, or the token from your emailed set-up link while you have no factor yet. A password alone never adds a factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_mfa_webauthn_remove(
    access_token="access_token",
    credential_id="credential_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**access_token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**credential_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**setup_token:** `typing.Optional[str]` — As [`MfaStepUpRequest::setup_token`].
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_mfa_webauthn_rename</a>(...) -> MfaFactorsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the name of one of your passkeys or security keys and returns your factors. A name is 1 to 64 characters with no control characters. Send an access token from a password sign-in made in the last 10 minutes, plus your own signed-in session, or the token from your emailed set-up link while you have no factor yet. A password alone never adds a factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_mfa_webauthn_rename(
    access_token="access_token",
    credential_id="credential_id",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**access_token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**credential_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — At most 64 characters, trimmed; not empty.
    
</dd>
</dl>

<dl>
<dd>

**setup_token:** `typing.Optional[str]` — As [`MfaStepUpRequest::setup_token`].
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_mfa_webauthn_create</a>(...) -> MfaFactorsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Registers the passkey or security key the browser just created, with an optional name, and returns your factors. Send the same access token as to `POST /account/mfa/webauthn-registrations`, plus your own signed-in session, or the token from your emailed set-up link while you have no factor yet. A password alone never adds a factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_mfa_webauthn_create(
    access_token="access_token",
    credential="credential",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**access_token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**credential:** `str` — The browser's attestation (`PublicKeyCredential` JSON from `navigator.credentials.create`), as a string.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — What the user calls it, at most 64 characters. Absent keeps the name Cognito generates.
    
</dd>
</dl>

<dl>
<dd>

**setup_token:** `typing.Optional[str]` — As [`MfaStepUpRequest::setup_token`].
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_mfa_webauthn_register</a>(...) -> WebAuthnRegistrationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the options the browser needs to create a new passkey or security key. Finish by sending the new credential to `POST /account/mfa/webauthn-credentials`. Send the access token `POST /auth/password-step-up-answers` returned in the last 10 minutes (no other sign-in's token is taken), plus your own signed-in session, or the token from your emailed set-up link while you have no factor yet. A password alone never adds a factor.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_mfa_webauthn_register(
    access_token="access_token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `MfaStepUpRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_set_password</a>(...) -> SetPasswordResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the account's password with the token from an emailed set-up or reset link, and activates the user. No sign-in is required: the token is the proof. A signed-in browser is refused with 409, so sign out first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_set_password(
    password="password",
    token="token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**password:** `str` — New password. Validated against Cognito's pool policy server-side; clients should also enforce minimum length 8.
    
</dd>
</dl>

<dl>
<dd>

**token:** `str` — The signed setup token from the email link / invitation redemption response.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">account_setup_token_lookup</a>(...) -> SetupTokenLookupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Says whether a set-up link can still set a password or only set up a second factor, and returns the email it was sent to. No sign-in is required: the token in the body is the proof, and every invalid, expired or used-up token is the same 403. A signed-in browser is refused with 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.account_setup_token_lookup(
    token="token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**token:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">break_glass_get</a>() -> typing.Optional[BreakGlassResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the active break-glass on your current sign-in session, or 204 when there is none.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.break_glass_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">break_glass_create</a>(...) -> BreakGlassResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Gives a workspace owner or admin workspace-wide access for one hour on this sign-in session. Give a reason of up to 500 characters, and prove it is you with a passkey or security key, or a password sign-in with an authenticator code, made in the last 10 minutes. The workspace's admins are alerted. A session holds one break-glass at a time.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, BreakGlassStepUp_Webauthn

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.break_glass_create(
    reason="reason",
    step_up=BreakGlassStepUp_Webauthn(
        credential="credential",
        email="email",
        session="session",
        slug="slug",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**reason:** `str` — Why. Required, 1–500 characters after trimming, with no control character but a line break. It marks every action taken under the break-glass and is sent to the workspace's admins.
    
</dd>
</dl>

<dl>
<dd>

**step_up:** `BreakGlassStepUp` — How the caller proved, moments ago, that they are who their session says.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">break_glass_delete</a>() -> typing.Optional[BreakGlassResponse]</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ends the active break-glass on your current sign-in session and returns it, or 204 when there was none.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.break_glass_delete()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">client_failure_create</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Records that a passkey or security-key step failed in the app before it reached the server: which step, which app, and the error's name and code. No sign-in is required. A well-formed report is answered 204 with no body, whatever it says.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.client_failure_create(
    app_version="app_version",
    ceremony="sign_in",
    error_code="error_code",
    error_name="error_name",
    os_version="os_version",
    platform="web",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**ceremony:** `Ceremony` 
    
</dd>
</dl>

<dl>
<dd>

**error_code:** `str` — The platform's own code, when it has one: an iOS error's domain and number (`com.apple.AuthenticationServices.AuthorizationError:1004`), or the DOM error an Android one carries.
    
</dd>
</dl>

<dl>
<dd>

**error_name:** `str` — The error's name: the browser's `NotAllowedError`, the iOS module's `ERR_USER_CANCELLED`, Android's `GetCredentialCancellationException`.
    
</dd>
</dl>

<dl>
<dd>

**os_version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**platform:** `ClientPlatform` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — The workspace the ceremony was for.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">get_config</a>(...) -> AuthConfigResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns what the sign-in page needs to start a sign-in: your workspace's id and its sign-in client settings. Name the workspace by `slug` or `workspace_id`. No sign-in is required.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.get_config()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace_id:** `typing.Optional[str]` — Workspace id; use this or `slug`
    
</dd>
</dl>

<dl>
<dd>

**slug:** `typing.Optional[str]` — Workspace slug, the first part of your Vergefold web address
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">list_public_idps</a>(...) -> PagePublicIdp</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the enabled identity providers (SSO) people can sign in with, for the workspace named by `slug`, a page at a time: follow `next_cursor` until it is null. No sign-in is required.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.list_public_idps(
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — Workspace slug, the first part of your Vergefold web address
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">logout</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Clears the browser's session cookies and, when the caller is signed in, ends the sign-in session. It succeeds even when the session has expired or is missing, so a browser can always sign out.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.logout()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">password_step_up_answer</a>(...) -> PasswordStepUpResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers the challenge `POST /auth/password-step-ups` or a previous answer returned: the SRP proof computed from your password, then the code from your authenticator app when the account has one. Once every challenge is answered, `access_token` is the proof `POST /account/mfa/webauthn-registrations` and `POST /account/mfa/webauthn-credentials` take. It does not sign you in.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.password_step_up_answer(
    challenge="password_verifier",
    session="session",
    slug="slug",
    username="username",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**challenge:** `PasswordStepUpChallengeName` 
    
</dd>
</dl>

<dl>
<dd>

**session:** `str` — The `session` of the challenge answered, verbatim.
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**username:** `str` — The `username` of the challenge answered, verbatim.
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` — For `software_token_mfa`: the six-digit code.
    
</dd>
</dl>

<dl>
<dd>

**password_claim_secret_block:** `typing.Optional[str]` — For `password_verifier`: the challenge's `secret_block`.
    
</dd>
</dl>

<dl>
<dd>

**password_claim_signature:** `typing.Optional[str]` — For `password_verifier`.
    
</dd>
</dl>

<dl>
<dd>

**timestamp:** `typing.Optional[str]` — For `password_verifier`: the time the signature was made, as the SRP client formats it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">password_step_up_start</a>(...) -> PasswordStepUpResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Begins the password check that adding a passkey or security key needs. Send SRP's `A`, computed from your password in the app; the password itself is never sent. Answer the challenge with `POST /auth/password-step-up-answers`. No sign-in is required: a set-up link's first factor may be a passkey.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.password_step_up_start(
    email="email",
    slug="slug",
    srp_a="srp_a",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — Workspace subdomain slug.
    
</dd>
</dl>

<dl>
<dd>

**srp_a:** `str` — SRP's `A`, in hex, computed in the browser. The password itself is never sent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">refresh</a>(...) -> RefreshResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Renews the session's access token. A browser sends its workspace's slug in the body and the refresh token rides the `__Host-vf_refresh` cookie; the native app, which has no cookie jar, sends the refresh token in the body too and reads the new access token from the response. Every failure, including a missing credential, is the same 401; sign in again when you get one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.refresh(
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**slug:** `str` — Workspace subdomain the refresh was issued under (matches the slug used in `GET /auth/config?slug=…` and the browser's `<slug>.vergefold.com` URL).
    
</dd>
</dl>

<dl>
<dd>

**refresh_token:** `typing.Optional[str]` — The refresh token, for callers with no cookie jar (the native app). Absent for a browser: the credential arrives as `__Host-vf_refresh`. When present it wins over the cookie, and the response carries the new access token in the body instead of `Set-Cookie`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">session_create</a>(...) -> SessionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exchanges the tokens from a fresh sign-in for the browser's session cookies and returns the signed-in user. A password sign-in also needs a second factor; when it is missing, the 403 says whether to set one up or to sign in with a passkey or security key. The body must be JSON, and cross-site browser requests are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.session_create(
    access_token="access_token",
    refresh_token="refresh_token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**access_token:** `str` — The Cognito **access** token. Without that this endpoint would set a cookie from an attacker-chosen string. At most 16 KiB.
    
</dd>
</dl>

<dl>
<dd>

**refresh_token:** `str` — The Cognito **refresh** token. Not verified — it is opaque to us and only Cognito can judge it; it is stored in the `__Host-vf_refresh` cookie and presented back at `POST /auth/refresh`, where Cognito does.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">webauthn_finish</a>(...) -> SessionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers the challenge with the passkey or security-key assertion. When it verifies, sets the session cookies and returns the signed-in user. Only a key registered through Vergefold is accepted. The native app, which has no cookie jar, sets `tokens_in_body` and reads the session's tokens from the response's `tokens`; a browser that sets it is refused with a 400.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.webauthn_finish(
    credential="credential",
    email="email",
    session="session",
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credential:** `str` — The browser's assertion (`PublicKeyCredential` JSON), as a string. Its `id` must be a recorded credential. At most 64 KiB.
    
</dd>
</dl>

<dl>
<dd>

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**session:** `str` — `WebAuthnStartResponse.session`, verbatim.
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**tokens_in_body:** `typing.Optional[bool]` — `true` from the native app, which has no cookie jar: the response then carries the session's tokens in `SessionResponse.tokens`. Refused with a 400 from a browser — a request carrying `Origin` or `Sec-Fetch-Site`, headers page script can neither set nor remove — so a browser's tokens stay in its `HttpOnly` cookies. A transport concern, read by the route; the sign-in itself ignores it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">webauthn_start</a>(...) -> WebAuthnStartResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Begins signing in with a passkey or security key and returns the challenge for the browser to answer. No sign-in is required. An account with no passkey or security key, or an unknown workspace, is a 400. An unknown email gets either answer at random, a challenge no assertion can finish or the 400, so the answer never says whether an account exists.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.webauthn_start(
    email="email",
    slug="slug",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**slug:** `str` — Workspace subdomain slug — selects the workspace's Cognito app client.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">delegation_code_create</a>(...) -> DelegationCodeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a one-time code for a workspace delegated to this one, for you to pass to that workspace's sign-in. You must be on one of the groups the delegation names; the code carries the ones you are on.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.delegation_code_create(
    client_id="client_id",
    response_type="response_type",
    scope="scope",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**client_id:** `str` — The delegation's id, which is its client id.
    
</dd>
</dl>

<dl>
<dd>

**response_type:** `str` — Must be `code`.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `str` — Space-separated scopes; must include `openid`.
    
</dd>
</dl>

<dl>
<dd>

**nonce:** `typing.Optional[str]` — Echoed in the id token.
    
</dd>
</dl>

<dl>
<dd>

**redirect_uri:** `typing.Optional[str]` — Where the customer's sign-in asked for the code. When sent, it must be the delegation's own; the code goes there either way.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">delegation_pass_create</a>(...) -> DelegationPassResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a single-use pass, valid for a minute, that signs you in to a workspace delegated to this one without signing in here again. The Vergefold apps use it when you open a managed workspace. You must be on one of the groups the delegation names.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.delegation_pass_create(
    delegation_id="delegation_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**delegation_id:** `str` — The delegation to open.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">delegation_pass_redeem</a>(...) -> DelegationCodeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The same answer as `POST /oauth/delegation-codes`, for a caller holding a pass from `POST /oauth/delegation-passes` instead of a session. The pass works once.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.delegation_pass_redeem(
    client_id="client_id",
    pass_token="pass_token",
    response_type="response_type",
    scope="scope",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**client_id:** `str` — The delegation's id, which is its client id. Must be the pass's.
    
</dd>
</dl>

<dl>
<dd>

**pass_token:** `str` — The pass the app was given.
    
</dd>
</dl>

<dl>
<dd>

**response_type:** `str` — Must be `code`.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `str` — Space-separated scopes; must include `openid`.
    
</dd>
</dl>

<dl>
<dd>

**nonce:** `typing.Optional[str]` — Echoed in the id token.
    
</dd>
</dl>

<dl>
<dd>

**redirect_uri:** `typing.Optional[str]` — When sent, must be the delegation's own sign-in.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">oauth_introspect</a>(...) -> OauthIntrospectAuthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Says whether an access token this workspace issued is live, and if so its scopes, subject and expiry (OAuth 2.0 token introspection, RFC 7662). A revoked, expired or unknown token is `{"active": false}`, never an error, and so is one resolution would refuse: a deleted client's, an uninstalled installation's, a deleted agent's, or the agent of a person who is deactivated or removed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.oauth_introspect(
    token="token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**token:** `str` — An access token, or a sign-in's refresh token.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">oauth_revoke</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Revokes an access token, or ends the sign-in a refresh token belongs to (OAuth 2.0 token revocation, RFC 7009). It answers `200` for an unknown or already expired token too.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.oauth_revoke(
    token="token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**token:** `str` — An access token, or a sign-in's refresh token.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.auth.<a href="src/vergefold/auth/client.py">oauth_token</a>(...) -> OauthTokenAuthResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Exchanges a client id and secret for a short-lived access token (OAuth 2.0 client credentials).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.auth.oauth_token(
    client_id="client_id",
    client_secret="client_secret",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**client_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**client_secret:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**grant_type:** `typing.Literal` — `client_credentials`, `authorization_code`, `refresh_token` or `urn:ietf:params:oauth:grant-type:token-exchange`.
    
</dd>
</dl>

<dl>
<dd>

**code:** `typing.Optional[str]` — `authorization_code`: the code `POST /oauth/authorize` returned.
    
</dd>
</dl>

<dl>
<dd>

**code_verifier:** `typing.Optional[str]` — `authorization_code`: the PKCE verifier the code was requested with.
    
</dd>
</dl>

<dl>
<dd>

**redirect_uri:** `typing.Optional[str]` — `authorization_code`: the redirect address the code was sent to.
    
</dd>
</dl>

<dl>
<dd>

**refresh_token:** `typing.Optional[str]` — `refresh_token`: the sign-in's current refresh token.
    
</dd>
</dl>

<dl>
<dd>

**resource:** `typing.Optional[str]` — `authorization_code` and `refresh_token`: the resource the token is for. It may only repeat the one the sign-in was approved for.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[str]` — Space-separated scopes, to narrow the token below the client.
    
</dd>
</dl>

<dl>
<dd>

**subject_token:** `typing.Optional[str]` — Token exchange: the sign-in token being exchanged, or a CI job's token for a federated client.
    
</dd>
</dl>

<dl>
<dd>

**subject_token_type:** `typing.Optional[str]` — Token exchange: the type of `subject_token`, when given.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## alerts
<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">list</a>(...) -> AlertListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Newest first by the time each alert opened. Only alerts you may see. A page may hold fewer than `limit` alerts, even none, while `next_cursor` is set: follow it until it is null. There is no total.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `typing.Optional[str]` — Comma-separated: one or more of open, acknowledged, resolved
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[str]` — One of informational, low, medium, high, critical
    
</dd>
</dl>

<dl>
<dd>

**origin:** `typing.Optional[str]` — rule, system or group, or one origin: rule:<rule id>, system:<kind> or group:<kind>
    
</dd>
</dl>

<dl>
<dd>

**related_to:** `typing.Optional[str]` — An alert id. Only the alerts with the same key as that alert, from any origin. An alert you may not see answers 404, as GET /alerts/{id} does
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Repeatable; every one must match: `team` or `team:payments`, lowercase. `vf_scope:eu` matches the alerts scoped to `eu`.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's next_cursor
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — A whole number from 1 to 100; 50 when absent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">entity_lookup</a>(...) -> AlertListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The alerts rules raised whose key names this entity: `<kind>:<name>`, or `<yyyy-MM-dd>:<kind>:<name>`, the whole name, case included. Only alerts you may see, newest first by the time each alert opened. A page may hold no alerts while `next_cursor` is set: follow it until it is null. A page holds at most 50. The name goes in the body, so that it stays out of every URL.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.entity_lookup(
    entity="entity",
    entity_kind="user",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entity:** `str` — The entity's whole name, case included.
    
</dd>
</dl>

<dl>
<dd>

**entity_kind:** `EntityKind` 
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">system_integrations_get</a>() -> SystemAlertIntegrationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the ids of the integrations that receive your workspace's system alerts. The list is empty until an admin sets it. Owners and admins only; app credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.system_integrations_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">system_integrations_update</a>(...) -> SystemAlertIntegrationsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the list of integrations that receive your workspace's system alerts and returns the stored list. Send at most 32 alert integration ids (`intg-…`), none repeated. An id that names no integration is kept but delivers nothing. Owners and admins only; app credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.system_integrations_update(
    system_alert_integration_ids=[
        "system_alert_integration_ids"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**system_alert_integration_ids:** `typing.List[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">list_unopened</a>(...) -> AlertListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The system alerts you have not opened, among the 50 newest, newest first. There are no further pages. Only owners and admins see system alerts, so for anyone else the list is empty.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.list_unopened()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">get</a>(...) -> AlertResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one alert, with who acknowledged and who resolved it, and when. Reading it does not mark it opened. An alert you may not see answers 404, as an unknown id does.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Alert id (`alr-…`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">update</a>(...) -> AlertTagsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the alert's tags of ours with `tags`: a field left out keeps them, `[]` clears them. At most 20, lowercase `key` or `key:value`; a key starting `vf_` is refused. You must be allowed to act on the alert, not only read it. The write is conditional on the tags you read: if someone changed them since, this answers 409, and you read the alert again and resend.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Alert id (`alr-…`)
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[Tags]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">acknowledge</a>(...) -> AlertTransitionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks the alert acknowledged, recorded as you. The first acknowledgement stands, and a repeat by anyone succeeds without changing it. You must be allowed to act on the alert, not only read it. A resolved alert answers 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.acknowledge(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Alert id (`alr-…`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this alert in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the alert may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The alert's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">mark_opened</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Takes a system alert off your own unopened list. It changes nothing anyone else sees, so read access to alerts is enough. A repeat succeeds; on a rule alert it does nothing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.mark_opened(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Alert id (`alr-…`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.alerts.<a href="src/vergefold/alerts/client.py">resolve</a>(...) -> AlertTransitionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Marks the alert resolved, recorded as you unless Vergefold resolved it first. A repeat succeeds. You must be allowed to act on the alert, not only read it. The next match on the same key opens a new alert. The body is optional: on a rule's alert it may carry a verdict (`true_positive`, `expected` or `false_positive`), a note, a target (this alert's rule, the entity its row names, and a feature of its explanation you name) and, for `expected`, how many days it holds (1, 7 or 30; 7 by default). Sent again for an alert that is already resolved, the verdict replaces the one recorded before, target and period included. On a rule's alert the body may also carry `absorb_days` (1, 7 or 30), with or without a verdict: until then, rows on the same key update this resolved alert and deliver nothing. `0` stops that now.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, ResolveAlertRequest

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.alerts.resolve(
    id="id",
    request=ResolveAlertRequest(),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Alert id (`alr-…`)
    
</dd>
</dl>

<dl>
<dd>

**request:** `typing.Optional[ResolveAlertRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Apps
<details><summary><code>client.apps.<a href="src/vergefold/apps/client.py">list</a>(...) -> PageAppResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the apps of every group you are on, a page at a time. Follow `next_cursor` until it is null. `group` narrows it to one of them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.apps.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**group:** `typing.Optional[str]` — Only this group's apps. It must be one of your groups, or the request is a 400
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/vergefold/apps/client.py">create</a>(...) -> AppResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an app in one of your groups. The app acts as a member of that group: it reaches what the group reaches, within the scopes of the client it signs in with. Name the group in `group_id`; on one group you may leave it out, on several a request naming none is refused with 400. Then create a client for it. App credentials and agents cannot call it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.apps.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` — Human-friendly label. Required, max 80 chars. Surfaces in the admin UI and every audit line touching the app.
    
</dd>
</dl>

<dl>
<dd>

**data_group_id:** `typing.Optional[str]` — The group whose reach (data scopes) decides which rows the app reads, as a person in only that group would. Absent: the app reads no scoped row. Only a member of the group may name it.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Optional free-form description. Shown on the app's page to everyone who can see the app; the create and update requests that carry it are kept in the audit trail.
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `typing.Optional[str]` — The group the app belongs to and acts as a member of: one of your groups. Optional when you are on one group; on several, a request naming none is refused with a 400 naming them.
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — The role the app acts with: `viewer`, `analyst`, `editor` (the default) or a custom role's id (`role-…`). Never `admin` or `owner`, and never holding a scope you do not.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/vergefold/apps/client.py">get</a>(...) -> AppResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one app of a group you are on. Anything else answers 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.apps.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — App id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/vergefold/apps/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the app and its clients; their tokens stop working at their next request. You must be on the app's group. `PATCH` with `status: inactive` is the reversible stop.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.apps.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — App id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/vergefold/apps/client.py">patch</a>(...) -> AppResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes an app's name, description or status. You must be on the app's group. Setting `status` to `inactive` stops its tokens working and can be undone. An app's group is fixed when it is created.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.apps.patch(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — App id
    
</dd>
</dl>

<dl>
<dd>

**data_group_id:** `typing.Optional[str]` — The app's data group. Absent leaves it; `null` clears it. Only a member of the group may name it, or change an app that names it; anyone who may manage the app may clear it, with no other change.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — The role the app acts with, as on create. It applies to its clients' tokens at their next request.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[AppStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.apps.<a href="src/vergefold/apps/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this app in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the app may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.apps.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The app's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Clients
<details><summary><code>client.clients.<a href="src/vergefold/clients/client.py">app_client_list</a>(...) -> PageClientResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the app's clients, in one page. You must be on the app's group; anyone else gets 404. App credentials cannot call it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.clients.app_client_list(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — App id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clients.<a href="src/vergefold/clients/client.py">create</a>(...) -> CreateClientResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a client credential for an app and returns its secret, shown only once. A token from it acts as the app, a member of the app's group, and never exceeds the client's scopes. A federated client signs in with your CI's identity token and gets no secret. You must be on the app's group. An app holds at most 2 clients; to rotate, create the new one, move to it, then delete the old one.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.clients.create(
    id="id",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — App id
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**federation:** `typing.Optional[ClientFederation]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — The role this client acts with: `viewer`, `analyst`, `editor` or a custom role's id (`role-…`), holding no scope its app's role or you do not. Leave it out to act with the app's role, whatever that is changed to.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clients.<a href="src/vergefold/clients/client.py">get</a>(...) -> ClientResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one client. You must be on its app's group; anyone else gets 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.clients.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Client id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clients.<a href="src/vergefold/clients/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a client so it can no longer sign in. Tokens it already obtained are refused from their next request. You must be on its app's group; anyone else gets 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.clients.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Client id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.clients.<a href="src/vergefold/clients/client.py">patch</a>(...) -> ClientResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes a client's name or scopes. Scopes are only ones an app may hold. You must be on its app's group; anyone else gets 404. Narrowing the scopes applies to tokens issued after the change: a token already issued keeps its scopes until it expires, at most 15 minutes later. To end one such token at once, revoke it at `POST /oauth/revoke`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.clients.patch(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Client id
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — The role this client acts with, as on create. Applies at its tokens' next request.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## asks
<details><summary><code>client.asks.<a href="src/vergefold/asks/client.py">answer</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers once, using the secret from the link. `yes` resolves the alert as expected activity; `no` raises its severity one step. An alert already resolved only records the answer. No sign-in is needed. A link that is unknown, already answered otherwise or expired answers 403; sending the same answer again succeeds and changes nothing more.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.asks.answer(
    ask="ask",
    answer="yes",
    secret="secret",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ask:** `str` — The reference from the link, before its last `.`. The secret goes in the request body, never the path.
    
</dd>
</dl>

<dl>
<dd>

**answer:** `AskAnswer` — `yes`: it was you. `no`: it was not.
    
</dd>
</dl>

<dl>
<dd>

**secret:** `str` — As for the lookup.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.asks.<a href="src/vergefold/asks/client.py">lookup_by_token</a>(...) -> AskLookupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows what a playbook asked you, using the secret from the link it sent. No sign-in is needed. A link that is unknown, whose answer has reached the alert, or expired answers 403.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.asks.lookup_by_token(
    ask="ask",
    secret="secret",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**ask:** `str` — The reference from the link, before its last `.`. The secret goes in the request body, never the path.
    
</dd>
</dl>

<dl>
<dd>

**secret:** `str` — The part of the link after `#` that follows the last `.`. It goes in the body, never the path.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## assets
<details><summary><code>client.assets.<a href="src/vergefold/assets/client.py">list</a>(...) -> PageAssetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the assets you may read, each with its home and the count of its exposures. The same slices and permissions as the exposures; the `severity`, `status` and `kind` filters apply to exposures only. Each asset lists the cloud tags it shows (an AWS or Azure tag, a Google Cloud or Kubernetes label; no asset shows any yet) in `tags`, with `source: cloud`; `tag` keeps the assets that hold every one named.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.assets.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[str]` — Only exposures of this severity, as the source wrote it.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — Only exposures in this status. `accepted` lists the exposures with a live acceptance, which the default list leaves out.
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[str]` — Only exposures of this kind (`cve`, a posture check kind, ...).
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `typing.Optional[str]` — Only what belongs to this service.
    
</dd>
</dl>

<dl>
<dd>

**unassigned:** `typing.Optional[bool]` — Only what belongs to no service and has no holder to route to. Needs `services:read`; not with `service_id`.
    
</dd>
</dl>

<dl>
<dd>

**entity_id:** `typing.Optional[str]` — Exposures only, ignored by `GET /assets`: just this asset's.
    
</dd>
</dl>

<dl>
<dd>

**mine:** `typing.Optional[bool]` — `GET /assets` only: just the assets the caller holds or whose service their group maintains. Not with `unassigned`.
    
</dd>
</dl>

<dl>
<dd>

**asset_kind:** `typing.Optional[str]` — `GET /assets` only: just assets of this posture kind (`cloud_resource`, `host`, `image`, `function`, `repo` or `pipeline`); any other value is a 400.
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Repeatable; every one must match: `team` or `team:payments`, lowercase. Matches a cloud tag only if, lowercased, it fits the tag syntax; a `vf_` key never matches one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/vergefold/assets/client.py">posture_overview_get</a>(...) -> PostureOverviewResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One row per direct report and per service you lead, and fixed rows for what you hold, for groups with no lead and for unassigned assets, each with its assets by colour, its open exposures and twelve weekly points (VF-1637). A SOC role's top level adds a row for each root of the tree; a Member's top level counts what they read from outside their line in the row for what they hold. `person_id` opens a report's breakdown: a person below you in the reporting line or in the line of someone who delegated theirs to you (a delegation lapses when you leave that line); a SOC role may open anyone. The counts are of the assets you may read, so a Member's rows are their slices'.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.assets.posture_overview_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**person_id:** `typing.Optional[str]` — Open this person's breakdown instead of your own: a person below you in the reporting line, or in the line of someone who delegated theirs to you. A SOC role may open anyone.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.assets.<a href="src/vergefold/assets/client.py">posture_summary_list</a>(...) -> PagePostureSummaryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns each asset you may read with its colour and the number of its open exposures by severity, as the daily run at 11:30 UTC counted them. The colour is how far the worst open exposure, less accepted ones, is past the time allowed for its severity: red past it, yellow past half of it, else green. Pass `week` (`2026-W51`) for a past week, kept for twelve; it shows what its run counted, accepted exposures included. The same slices and permissions as the exposures; `unassigned` needs `services:read` and cannot be combined with `service_id`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.assets.posture_summary_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `typing.Optional[str]` — Only what belongs to this service.
    
</dd>
</dl>

<dl>
<dd>

**unassigned:** `typing.Optional[bool]` — Only what belongs to no service and has no holder to route to. Needs `services:read`; not with `service_id`.
    
</dd>
</dl>

<dl>
<dd>

**week:** `typing.Optional[str]` — The ISO week to read (`2026-W51`) instead of the latest run. Weeks are kept for twelve weeks.
    
</dd>
</dl>

<dl>
<dd>

**entity_id:** `typing.Optional[str]` — Only this asset: what "Check now" reads its `reported_at` from (VF-1644).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## exposures
<details><summary><code>client.exposures.<a href="src/vergefold/exposures/client.py">asset_check</a>(...) -> AssetCheckResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Rescans one AWS asset and refreshes its posture summary rows (VF-1644), without waiting for the daily run. It answers 202 at once; the check runs after: `GET /assets/{entity_id}/checks/{id}` says when it ended and why it failed, and a check that succeeded moves the asset's `reported_at` in `GET /posture-summaries`. A Member checks the assets in their slices; anyone else needs `exposures:read` and reach to the asset. An asset that is not an AWS inventory asset, or has no recorded account, region or service, is a 400 whose `reason` is `asset_check_unsupported`. One asset is checked once in 5 minutes; a person and their agents check `asset_checks_per_day_person` a day and the workspace `asset_checks_per_day` (UTC days): past one, 429 with `Retry-After`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exposures.asset_check(
    entity_id="entity_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entity_id:** `str` — Asset id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exposures.<a href="src/vergefold/exposures/client.py">asset_check_get</a>(...) -> AssetCheckResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One check's state (VF-1644): `queued`, `running`, `succeeded` or `failed`, with `error_message` when it failed. Only the person who started it, or their agents, reads it; anyone else, or a check of another asset, is a 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exposures.asset_check_get(
    entity_id="entity_id",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entity_id:** `str` — Asset id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Check id, from the 202
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exposures.<a href="src/vergefold/exposures/client.py">get</a>(...) -> ExposureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One exposure on one asset, with its fix in `remediation` (VF-1646). An exposure id repeats on every asset it is found on, so the asset says which. An accepted exposure is returned too, with its acceptance. The same slices and permissions as the list: a Member reads the exposures of the assets they maintain or lead; anyone else needs `exposures:read` and reach to the asset.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exposures.get(
    entity_id="entity_id",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entity_id:** `str` — Asset id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Exposure id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exposures.<a href="src/vergefold/exposures/client.py">list</a>(...) -> PageExposureResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the exposures you may read (`entity_id` limits them to one asset), in exposure id order: a vulnerability or a misconfiguration on an asset, with its severity, status, the asset it is on, who holds the asset and, when known, whether the CVE is exploited. A person without the SOC roles sees only the exposures of the assets they maintain or lead; anyone else needs `exposures:read` and sees what their data scopes cover. `unassigned` needs `services:read` and cannot be combined with `service_id`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exposures.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[str]` — Only exposures of this severity, as the source wrote it.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[str]` — Only exposures in this status. `accepted` lists the exposures with a live acceptance, which the default list leaves out.
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[str]` — Only exposures of this kind (`cve`, a posture check kind, ...).
    
</dd>
</dl>

<dl>
<dd>

**service_id:** `typing.Optional[str]` — Only what belongs to this service.
    
</dd>
</dl>

<dl>
<dd>

**unassigned:** `typing.Optional[bool]` — Only what belongs to no service and has no holder to route to. Needs `services:read`; not with `service_id`.
    
</dd>
</dl>

<dl>
<dd>

**entity_id:** `typing.Optional[str]` — Exposures only, ignored by `GET /assets`: just this asset's.
    
</dd>
</dl>

<dl>
<dd>

**mine:** `typing.Optional[bool]` — `GET /assets` only: just the assets the caller holds or whose service their group maintains. Not with `unassigned`.
    
</dd>
</dl>

<dl>
<dd>

**asset_kind:** `typing.Optional[str]` — `GET /assets` only: just assets of this posture kind (`cloud_resource`, `host`, `image`, `function`, `repo` or `pipeline`); any other value is a 400.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exposures.<a href="src/vergefold/exposures/client.py">accept</a>(...) -> AcceptanceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A person accepts the risk of an exposure until a date at most 90 days ahead, with a reason (VF-1633). The exposure leaves the default list at once and is open again when the date passes. Only a person signed in may accept: an app, an agent or a playbook is refused. A Member accepts the exposures of the assets they maintain or lead; anyone else needs `exposures:accept` and reach to the exposure, or `declarations:write`. `DELETE /declarations/{id}` with the returned id revokes it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exposures.accept(
    id="id",
    reason="reason",
    until="until",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Exposure id
    
</dd>
</dl>

<dl>
<dd>

**reason:** `str` — Why the risk is accepted. Plain text, at most 1000 characters.
    
</dd>
</dl>

<dl>
<dd>

**until:** `str` — When the acceptance ends and the exposure is open again: RFC 3339, after now and at most 90 days ahead.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exposures.<a href="src/vergefold/exposures/client.py">reopen</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ends an exposure's acceptance now, so it is open again. Calling it on an exposure with no acceptance succeeds. An app or an agent may call it. A Member needs the exposure in the slices they maintain or lead; anyone else needs `exposures:write` and reach to the exposure, or `declarations:write`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exposures.reopen(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Exposure id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## billing
<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">get</a>() -> BillingResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns your plan, usage limits, retention, auto top-up setting and whether a payment method is on file. Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">set_auto_top_up</a>(...) -> AutoTopUpSettings</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns auto top-up on or off, and sets when it buys and how much. When the credit balance falls below `below_credits`, Vergefold charges the default card for `buy_credits` credits, before tax, at most 3 times a calendar month (UTC) and one charge at a time. A declined charge turns auto top-up off and alerts the admins; turning it back on clears the failure. Owner only, and only in the workspace that manages your organization's billing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.set_auto_top_up(
    below_credits=1000000,
    buy_credits=1000000,
    enabled=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**below_credits:** `int` — Charge when the balance falls below this many credits, 1 to 100,000.
    
</dd>
</dl>

<dl>
<dd>

**buy_credits:** `int` — Buy this many credits each time, 1 to 100,000.
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `bool` — Whether auto top-up is on. Turning it on needs a default card, and clears a recorded failure.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">create_cancellation_request</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Asks Vergefold to cancel the plan of another workspace your organization pays for. Vergefold cancels it at the end of the period already paid for, and that workspace's owners and admins are told now. Its data is kept. Asking again while a request is open changes nothing. Owner only, and only in the workspace that manages your organization's billing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.create_cancellation_request(
    workspace="workspace",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**workspace:** `str` — The workspace's name, as `GET /billing/workspaces` lists it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">list_invoices</a>() -> PageInvoiceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every invoice since your subscription started, newest first, each with a link to view it online and to download a PDF. Owner only. The list is empty if you have never been billed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.list_invoices()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">list_payment_methods</a>() -> PagePaymentMethodResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns your saved cards, showing only the brand, last four digits and expiry. Admins and the owner only. The list is empty if no card has ever been added.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.list_payment_methods()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">delete_payment_method</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a saved card from your workspace. Owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.delete_payment_method(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Payment method id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">set_default_payment_method</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes a saved card the one top-ups are charged to. Owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.set_default_payment_method(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Payment method id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">plans</a>() -> PlanCatalogResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every plan with its prices and usage limits. No sign-in is needed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.plans()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">create_setup_intent</a>() -> SetupIntentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a one-time secret the billing page uses to add a card securely in the browser; card details never pass through Vergefold. Owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.create_setup_intent()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">list_tax_ids</a>() -> PageTaxIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns your workspace's tax IDs, such as an EU or UK VAT number, with Stripe's check of each against the issuing authority. Admins and the owner only. The list is empty if none has been added.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.list_tax_ids()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">create_tax_id</a>(...) -> TaxIdResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a tax ID to your workspace's billing account. Tax on your invoices takes it into account: an EU or UK business with a valid VAT number is not charged VAT (the reverse charge). `type` is `eu_vat` or `gb_vat`. A number of the wrong shape, or one that is not accepted, is refused with a `400`. Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.create_tax_id(
    type="eu_vat",
    value="value",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**type:** `TaxIdType` — `eu_vat` (an EU VAT number, with its country prefix) or `gb_vat` (a UK VAT number).
    
</dd>
</dl>

<dl>
<dd>

**value:** `str` — The number, such as `DE123456789`. Spaces, dots and dashes are removed.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">delete_tax_id</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a tax ID from your workspace's billing account. Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.delete_tax_id(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Tax ID id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">top_up</a>(...) -> TopUpResponse</code></summary>
<dl>
<dd>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.top_up(
    credits=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**credits:** `int` — Whole credits to buy, 1 to 100,000. A credit lists at one US dollar.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">usage</a>() -> UsageResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Get this month's usage
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.usage()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.billing.<a href="src/vergefold/billing/client.py">list_workspaces</a>() -> PageOrganizationWorkspaceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every workspace of your organization, this one included, with its region, plan and status. Read-only. Owner only, and only in the workspace that manages your organization's billing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.billing.list_workspaces()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Workspaces
<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">contact_message_create</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sends a message to Vergefold from the signed-in person. Vergefold replies by email to the address on your account. A person may send a few messages a day. App and agent credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.contact_message_create(
    note="note",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**note:** `str` — What you want to tell Vergefold. Line breaks are kept.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">crash_report_setting_update</a>(...) -> CrashReportSetting</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Says whether the apps of your workspace's people may send crash reports, and returns what is stored. While it is on, each person's app asks them once on each device, and only a device whose person said yes sends reports. While it is off, every report is refused. A report holds the error's name, its stack in Vergefold's own code, the screen's route, and the app and OS versions: never the error's message, anything a person typed, any value or any email. Owners and admins only, or an agent capped at Admin acting for one. App credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.crash_report_setting_update(
    enabled=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CrashReportSetting` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">crash_report_create</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Records a JavaScript error that reached the app: the error's name, at most 50 frames of its stack in Vergefold's own code, the screen's route template, the app and OS versions, and the platform. The body is at most 16 KB, and a field it does not list is refused. A person signed in themselves only; app and agent credentials are refused. While your workspace's crash reports are off, every report is refused with `crash_reports_off`, and the app stops sending until it starts again.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, CrashFrame

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.crash_report_create(
    app_version="app_version",
    error_name="error_name",
    frames=[
        CrashFrame(
            column=1,
            file="file",
            function="function",
            line=1,
        )
    ],
    os_name="os_name",
    os_version="os_version",
    platform="web",
    route="route",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**app_version:** `str` — The release id on the web; the version and build number on iOS and Android.
    
</dd>
</dl>

<dl>
<dd>

**error_name:** `str` — The error's type or name: `TypeError`, `ApiError`.
    
</dd>
</dl>

<dl>
<dd>

**frames:** `typing.List[CrashFrame]` — The stack, innermost first, in our own bundle only.
    
</dd>
</dl>

<dl>
<dd>

**os_name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**os_version:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**platform:** `ClientPlatform` 
    
</dd>
</dl>

<dl>
<dd>

**route:** `str` — The screen's route template, `/alerts/[id]`: never the path with its values, never a query string.
    
</dd>
</dl>

<dl>
<dd>

**app_release:** `typing.Optional[str]` — The app's release id; empty when unknown or sent by an app older than this field.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">incident_contact_get</a>() -> IncidentContactResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the email address Vergefold writes to about operational and security incidents that affect your workspace, and whether it is confirmed. It is never used for billing or marketing. Answers 404 while your workspace has none. Owners and admins only, signed in themselves. App and agent credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.incident_contact_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">incident_contact_update</a>(...) -> IncidentContactResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets the email address Vergefold writes to about operational and security incidents, and returns it. A new address starts `unverified` and is sent a confirmation link, which works once and expires after 24 hours. When the address changes, the previous one is told. Sending the current address again sends a new link and keeps its state. A workspace can do this a few times a day. Owners and admins only, signed in themselves. App and agent credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.incident_contact_update(
    email="email",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` — One email address, at most 254 characters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">investigator_category_list</a>() -> InvestigatorCategoriesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns each detection category that is investigated or has been measured: whether it is on, on how many alerts a person's verdict was compared with the investigator's proposed one, how many matched, the matches in a row, and whether it is eligible (50 different rule-and-key situations matched in a row). Owners and admins only, or an agent capped at Admin acting for one. App credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.investigator_category_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">investigator_autonomy_update</a>(...) -> InvestigatorCategoryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces both action categories of one detection category: `record` (incidents, comments, links, messages and tickets) and `close` (resolving an alert as `expected` or `false_positive`). Turning one on needs the category to be eligible; turning one off is always allowed. A mismatch with a person's verdict, or a change of the investigator's model, turns both off. They gate what a playbook run on `investigation.concluded` may do. Owners and admins only, signed in themselves. App and agent credentials are refused, an agent capped at Admin included.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.investigator_autonomy_update(
    category="category",
    close=True,
    record=True,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**category:** `str` — The detection category: the first segment of its rules' keys
    
</dd>
</dl>

<dl>
<dd>

**close:** `bool` — Resolving an alert as `expected` or `false_positive`.
    
</dd>
</dl>

<dl>
<dd>

**record:** `bool` — Incidents, comments, links, messages and tickets.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">limits_list</a>() -> LimitsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every limit that applies to your workspace: the value in force, the default, whether Vergefold can raise it for you, and how many your workspace holds now where the limit is counted per workspace. Owners and admins only, or an agent capped at Admin acting for one. App credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.limits_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">limit_raise_request_create</a>(...) -> LimitRaiseRequestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Asks Vergefold to raise one of your workspace's limits. Only a limit whose `adjustable` is true can be asked for, and `requested_value` must be greater than its `value` in force. Vergefold decides, and emails the answer to your workspace's admins. One request per limit can be waiting at a time. Owners and admins only. App and agent credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.limit_raise_request_create(
    key="key",
    requested_value=1000000,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — The limit's `key`, as `GET /limits` lists it
    
</dd>
</dl>

<dl>
<dd>

**requested_value:** `int` — The value you are asking for. It must be greater than the limit's `value` in force.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">model_families_get</a>() -> ModelFamiliesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every model family the investigator and query drafts could use, with its developer's country and whether your workspace uses it. `editable` is false on a workspace Vergefold hosts, which uses US-developed models only. Owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.model_families_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">model_families_update</a>(...) -> ModelFamiliesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the families your workspace's investigator and query drafts may use. Name at least one: an empty list is refused. Only a workspace in your own account can change them; one Vergefold hosts is fixed to US-developed models and answers `409`. Owners and admins only, signed in themselves. App and agent credentials are refused, an agent capped at Admin included.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.model_families_update(
    model_families=[
        "amazon"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**model_families:** `typing.List[ModelFamily]` — At least one.
    
</dd>
</dl>

<dl>
<dd>

**models:** `typing.Optional[ModelChoiceRequest]` — A tier left out uses the default model.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">oauth_client_hosts_get</a>() -> ClientHosts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns your workspace's list of allowed hosts and whether the list is enforced. While it is not enforced, an agent on any host may ask to sign in. Owners and admins only, or an agent capped at Admin acting for one. App credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.oauth_client_hosts_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">oauth_client_hosts_update</a>(...) -> ClientHosts</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces your workspace's list of allowed hosts and says whether to enforce it, and returns what is stored. While enforced, an agent whose address is on a host that is not listed cannot sign in. `vf` always can. The list is kept while it is not enforced. Send at most 100 host names, in lower case, with no scheme, port, path or wildcard, and none repeated. A host matches exactly: listing `example.com` does not allow `agent.example.com`. Owners and admins only, or an agent capped at Admin acting for one. App credentials are refused.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.oauth_client_hosts_update(
    enforced=True,
    hosts=[
        "hosts"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ClientHosts` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">release_get</a>() -> ReleaseResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the id of the release your workspace is on, the same one every answer to a signed-in caller carries in its `vf-release` header. Quote it when you ask support about something you saw. Any signed-in app, any agent whose person is not a Member, and any person but a Member.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.release_get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">get</a>(...) -> WorkspaceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns your workspace. The id must be your own workspace's id. Any person who can query the workspace's data may call this.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Workspace id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Asks Vergefold to close your workspace. Vergefold operators complete the request, and your workspace keeps working until they do. Only the owner may call this, for their own workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Workspace id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.workspaces.<a href="src/vergefold/workspaces/client.py">update</a>(...) -> WorkspaceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes your workspace's name, whether invitations may go to people outside your workspace's domains, and which detection categories the investigator works, whether models run through Bedrock's global profile (`global_inference`), and whether people may ask for query drafts (`query_drafts`). Only the owner may call this, for their own workspace, except that an admin may send `investigator_categories`, `global_inference` or `query_drafts` alone, and only a person may set `global_inference` or `query_drafts`. The name must be 1 to 100 characters.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.workspaces.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Workspace id
    
</dd>
</dl>

<dl>
<dd>

**allow_external_invites:** `typing.Optional[bool]` — `settings.allow_external_invites`. Owner only.
    
</dd>
</dl>

<dl>
<dd>

**global_inference:** `typing.Optional[bool]` — Run models through Amazon Bedrock's global profile, where the model has a geographic profile (one without always uses global): inference may run in any AWS Region, not only your geography. Off by default. A person who is an owner or admin; agents and apps cannot change it.
    
</dd>
</dl>

<dl>
<dd>

**investigator_categories:** `typing.Optional[typing.List[str]]` — The detection categories to investigate alerts in, replacing the list: a rule key's first segment, such as `identity`. `[]` turns the investigator off. Admin or owner.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**query_drafts:** `typing.Optional[bool]` — Turn query drafts on or off. An owner or admin, and only a person.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## declarations
<details><summary><code>client.declarations.<a href="src/vergefold/declarations/client.py">list</a>(...) -> PageDeclarationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns what your workspace has declared about its own estate: entity importance, decoys, internal ranges and own domains. Everyone who can sign in may read them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.declarations.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[DeclarationKind]` — Return only declarations of this kind
    
</dd>
</dl>

<dl>
<dd>

**subject:** `typing.Optional[str]` — Return only the declaration about this entity, CIDR or domain, compared trimmed and in lower case
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.declarations.<a href="src/vergefold/declarations/client.py">create</a>(...) -> DeclarationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Declares an entity's importance (`low`, `normal`, `high` or `critical`), a decoy, an internal CIDR range or one of your own domains. A workspace holds one declaration per kind and subject. Analysts and admins may call this, but an importance below `normal`, an internal range or an own domain is for admins signed in as a person.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, Declaration_Importance

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.declarations.create(
    request=Declaration_Importance(
        entity="entity",
        tier="low",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `Declaration` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.declarations.<a href="src/vergefold/declarations/client.py">get</a>(...) -> DeclarationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one declaration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.declarations.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Declaration id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.declarations.<a href="src/vergefold/declarations/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a declaration. Removing an importance, or a decoy is for admins signed in as a person; an internal range or own domain needs only the write scope.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.declarations.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Declaration id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.declarations.<a href="src/vergefold/declarations/client.py">update</a>(...) -> DeclarationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes an importance's `tier`; a declaration of another kind has no field to change and is refused. Raising an importance is open to analysts and admins. Lowering it is for admins signed in as a person.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.declarations.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Declaration id
    
</dd>
</dl>

<dl>
<dd>

**tier:** `typing.Optional[Tier]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## delegations
<details><summary><code>client.delegations.<a href="src/vergefold/delegations/client.py">list</a>() -> PageDelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists every delegation this workspace is a side of, in any state, oldest first: service providers that offered to work it or work it now (`side` is `delegated`), and workspaces it offered to work or works (`managing`). Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.delegations.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.delegations.<a href="src/vergefold/delegations/client.py">create</a>(...) -> DelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Offers to work another workspace as its service provider, with groups of this one. The other workspace's owner accepts or declines, and chooses which of your groups get in and as which of its groups. You can offer the same workspace again only 24 hours after your last offer to it, whatever became of that one. Workspace owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.delegations.create(
    provider_group_ids=[
        "provider_group_ids"
    ],
    workspace="workspace",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**provider_group_ids:** `typing.List[str]` — Your groups whose people will work it (`grp-<16 hex>`), 1 to 50. The customer decides which of them get in, and as which of its groups. The offer carries each group's name as it is now; the customer sees names.
    
</dd>
</dl>

<dl>
<dd>

**workspace:** `str` — The customer's workspace: its slug, the first label of its address, or its id.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.delegations.<a href="src/vergefold/delegations/client.py">accept</a>(...) -> AcceptedDelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Accepts a service provider's offer to work this workspace. Map each offered provider group to one of your groups; a provider group you do not map gets no access. The provider's people then open this workspace from their own, as members of the groups you mapped, and are listed on Users, marked with the provider's name. Each sign-in lasts 24 hours. Revoke the delegation to end it. Workspace owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, DelegationGroupMapping

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.delegations.accept(
    id="id",
    group_mappings=[
        DelegationGroupMapping(
            group_id="group_id",
            provider_group_id="provider_group_id",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Delegation id (`dlg-…`)
    
</dd>
</dl>

<dl>
<dd>

**group_mappings:** `typing.List[DelegationGroupMapping]` — Each offered provider group you map, to one of your groups. A provider group you leave out gets no access. At least one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.delegations.<a href="src/vergefold/delegations/client.py">blocked_partners</a>(...) -> PageBlockedPartner</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The provider's people you removed from Users, by their identity in the provider's workspace. A blocked person cannot sign in here while the delegation lasts; revoking the delegation clears the list. Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.delegations.blocked_partners(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Delegation id (`dlg-…`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.delegations.<a href="src/vergefold/delegations/client.py">unblock_partner</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lets a removed partner sign in again through the provider. Lifting a block that is not there succeeds. Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.delegations.unblock_partner(
    id="id",
    subject="subject",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Delegation id (`dlg-…`)
    
</dd>
</dl>

<dl>
<dd>

**subject:** `str` — The partner's identity in the provider's workspace
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.delegations.<a href="src/vergefold/delegations/client.py">decline</a>(...) -> DelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Declines a service provider's offer to work this workspace. Final: the provider can offer again 24 hours after its offer. Workspace owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.delegations.decline(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Delegation id (`dlg-…`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.delegations.<a href="src/vergefold/delegations/client.py">revoke</a>(...) -> DelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ends a delegation, from either side: an offer not yet answered, or one accepted. Final and immediate: the provider's people can no longer open the workspace, and the customer's workspace removes them and ends their sessions. Workspace owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.delegations.revoke(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Delegation id (`dlg-…`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Domains
<details><summary><code>client.domains.<a href="src/vergefold/domains/client.py">list</a>(...) -> PageDomainResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns your workspace's domains. Domains not yet verified are left out unless `include_unverified` is true. Only admins may call this.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.domains.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**domain:** `typing.Optional[str]` — Return only the domain with exactly this name
    
</dd>
</dl>

<dl>
<dd>

**include_unverified:** `typing.Optional[bool]` — Include domains not yet verified; defaults to false
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/vergefold/domains/client.py">create</a>(...) -> DomainResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a domain to your workspace. It stays unverified until you publish the DNS TXT record for its verification token and verify it. The name is stored in lower case with no trailing dot, and cannot be changed later. Only admins may call this.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.domains.create(
    domain="domain",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `str` — The domain name, for example `example.com`. It is stored in lower case with no trailing dot.
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[DomainSettingsPatch]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/vergefold/domains/client.py">availability</a>(...) -> DomainAvailabilityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Tells you whether a domain is free to register in your workspace. Only admins may call this.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.domains.availability(
    domain="domain",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domain:** `str` — Domain name to check
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/vergefold/domains/client.py">get</a>(...) -> DomainResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one of your workspace's domains. Only admins may call this.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.domains.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Domain id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/vergefold/domains/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a domain from your workspace, with its settings. Only admins may call this. While an identity provider lists the domain, the delete is refused with 409 naming the providers in `identity_providers`; remove the domain from them first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.domains.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Domain id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/vergefold/domains/client.py">update</a>(...) -> DomainResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes a domain's settings. A setting left out keeps its value. The domain name cannot change; register the other domain instead. Only admins may call this. Turning `require_sso` on needs a verified domain that an enabled identity provider lists, and ends the password sessions of everyone on the domain except the owner.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.domains.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Domain id
    
</dd>
</dl>

<dl>
<dd>

**settings:** `typing.Optional[DomainSettingsPatch]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.domains.<a href="src/vergefold/domains/client.py">verify</a>(...) -> DomainResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Looks up the TXT record at `_vergefold-verification.<domain>` and marks the domain verified when it holds the domain's verification token. Only admins may call this. A missing or wrong record answers 422. A failed DNS lookup answers 503; retry later.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.domains.verify(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Domain id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## entities
<details><summary><code>client.entities.<a href="src/vergefold/entities/client.py">summary_lookup</a>(...) -> EntitySummaryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

What Vergefold has stored about a user, host or other entity over the last `days` days: per table and day, the hours it was active, the entities it shares edges with, its signals per rule and its risk. Only tables you may query are included. `live` names each table whose rows are not summarized, to be read with a query. The numbers lag the data by up to 10 minutes. An entity nothing is stored about answers no slices. The name goes in the body, so that it stays out of every URL.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.entities.summary_lookup(
    entity="entity",
    kind="user",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entity:** `str` — The entity's whole name, case included: 1 to 1024 bytes.
    
</dd>
</dl>

<dl>
<dd>

**kind:** `EntityKind` 
    
</dd>
</dl>

<dl>
<dd>

**days:** `typing.Optional[int]` — How many days to read, today (UTC) included: 1 to 90. 30 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.entities.<a href="src/vergefold/entities/client.py">unlink_list</a>(...) -> PageEntityUnlinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The pairs of entities an admin declared not one. Owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.entities.unlink_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.entities.<a href="src/vergefold/entities/client.py">unlink_create</a>(...) -> EntityUnlinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Declares that two entities are not one. The declaration is stored now; the inventory merge, once it runs, never links the pair and marks a link already written deleted. The order of the two ids does not matter, and declaring a pair again returns the stored declaration. Owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.entities.unlink_create(
    entity_a="entity_a",
    entity_b="entity_b",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**entity_a:** `str` — An entity id.
    
</dd>
</dl>

<dl>
<dd>

**entity_b:** `str` — The other entity id; not the same as `entity_a`. Order does not matter.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.entities.<a href="src/vergefold/entities/client.py">unlink_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lifts the declaration. Once the inventory merge runs, the pair may link again. Owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.entities.unlink_delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Unlink id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Exports
<details><summary><code>client.exports.<a href="src/vergefold/exports/client.py">create</a>(...) -> ExportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts an export of a table's rows as JSON, CSV or Parquet, for download or delivered to a destination you name. You need export access to the table, and a filter expression can narrow the rows. The export runs in the background: poll it until it completes, fails or is cancelled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exports.create(
    delivery_method="download",
    format="json",
    table_id="table_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**delivery_method:** `DeliveryMethod` 
    
</dd>
</dl>

<dl>
<dd>

**format:** `ExportFormat` 
    
</dd>
</dl>

<dl>
<dd>

**table_id:** `str` — The table to export. The preprocessor resolves it in the workspace catalog and gates the caller on `tables:export` (ownership ∪ grant); the exporter reads that table's Iceberg storage location.
    
</dd>
</dl>

<dl>
<dd>

**destination:** `typing.Optional[ExportDestination]` 
    
</dd>
</dl>

<dl>
<dd>

**filter_expression:** `typing.Optional[str]` — Optional VRL expression evaluated per row at encode time. Rows for which the program resolves to a truthy value land in the output; everything else is dropped. Compile-validated at the preprocessor — syntax errors surface as a 400 on this call. Empty / whitespace-only is treated as "no filter". At most 65536 bytes, a source program's limit.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exports.<a href="src/vergefold/exports/client.py">get</a>(...) -> ExportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one export and where it stands. Poll it until its status is completed, failed or cancelled.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exports.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Export id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exports.<a href="src/vergefold/exports/client.py">cancel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stops a queued or running export. Cancelling one that has already finished changes nothing. Answers 204 with no body: get the export to see where it stands.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exports.cancel(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Export id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exports.<a href="src/vergefold/exports/client.py">workspace_export_list</a>(...) -> PageWorkspaceExportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every full export of your workspace, newest first. Admins and owners only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exports.workspace_export_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exports.<a href="src/vergefold/exports/client.py">workspace_export_create</a>(...) -> WorkspaceExportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Writes every table's current data files (Parquet) and every resource's settings to a destination you name. The owner only, under break-glass. One full export runs at a time, and a new one may start 30 days after the previous one started, unless that one failed or was cancelled before it wrote anything. Full exports do not count toward your export usage limit.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, ExportDestination, S3Destination

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exports.workspace_export_create(
    destination=ExportDestination(
        s3=S3Destination(
            bucket="bucket",
            integration_id="integration_id",
            prefix="prefix",
            region="region",
        ),
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**destination:** `ExportDestination` — Where the export lands. Shape-checked at create (400 naming the first missing field); the role is assumed when the export runs.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exports.<a href="src/vergefold/exports/client.py">workspace_export_estimate</a>() -> WorkspaceExportEstimateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows how much a full export would write, from your tables' current sizes, and when the next one may start. It reads no data. Admins and owners only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exports.workspace_export_estimate()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exports.<a href="src/vergefold/exports/client.py">workspace_export_get</a>(...) -> WorkspaceExportResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one full export of your workspace and where it stands. Admins and owners only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exports.workspace_export_get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Export id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.exports.<a href="src/vergefold/exports/client.py">workspace_export_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stops a full export. A running one moves to cancelling, then to cancelled once it has stopped; one that has already finished is unchanged. Answers 204 with no body. Admins and owners only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.exports.workspace_export_delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Export id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Folders
<details><summary><code>client.folders.<a href="src/vergefold/folders/client.py">list</a>(...) -> PageFolderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The workspace's folders.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.folders.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/vergefold/folders/client.py">create</a>(...) -> FolderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a folder in the workspace. A `parent_id` must name a folder you can edit.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.folders.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**parent_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/vergefold/folders/client.py">get</a>(...) -> FolderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one folder you may read.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.folders.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Folder id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/vergefold/folders/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes an empty folder. You need write access to it. Move or delete the folders and notebooks in it first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.folders.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Folder id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/vergefold/folders/client.py">update</a>(...) -> FolderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the fields you send. You need write access to the folder. `parent_id` moves it into another folder you can edit, never into itself or a folder inside it; `null` moves it to the top level.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.folders.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Folder id
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Markdown. Absent leaves it as it is; blank (`""`) clears it.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**parent_id:** `typing.Optional[str]` — The folder to move this one into: one you may write, and neither this folder nor one inside it (a 400). Absent leaves it where it is; `null` moves it to the top level.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/vergefold/folders/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this folder in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the folder may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.folders.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The folder's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.folders.<a href="src/vergefold/folders/client.py">duplicate</a>(...) -> FolderCopyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Copies a folder with everything under it: every subfolder, and every notebook in one with its cells in the same order. The copy is named `<name> (Copy)` and sits where the original is; what is under it keeps its name. The folders and notebooks are the workspace's, like the originals. Only what you may edit is copied; `skipped` counts what you can read but not edit, and what you cannot read is neither copied nor counted. You need write access for the original folder and for the folder it is copied into. The whole copy is checked against the limits first, `folder_copy_items` (100 folders and notebooks in one copy) among them, so it is refused with nothing copied rather than copied in part; a copy that fails partway is removed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.folders.duplicate(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Folder id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## groups
<details><summary><code>client.groups.<a href="src/vergefold/groups/client.py">list</a>(...) -> PageGroupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the workspace's groups, a page at a time, with the role each grants. Member ids are listed for admins and for a group's own members; anyone else gets each group's member count only. Any person but a Member may call it, an app may not.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.groups.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.groups.<a href="src/vergefold/groups/client.py">create</a>(...) -> GroupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a group with no members. Admins and the owner only. A group may grant a role, `viewer` to `admin`, which every member then holds; only the owner may create one that grants `admin`, and none grants `owner`. A group name is unique in the workspace, compared without case; a name another group has answers 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.groups.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — The role every member holds through this group: `viewer`, `analyst`, `editor`, `admin`, or a custom role's id (`role-…`). Absent grants none. `owner` is refused, and `admin` is the owner's to set.
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[typing.List[str]]` — The data scopes this group's members reach: 1 to 50 scopes of `a-z`, `0-9`, `_` and `-`. Absent (or `null`) reaches everything. Setting it is an admin's, and a group granting Admin cannot have any.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.groups.<a href="src/vergefold/groups/client.py">get</a>(...) -> GroupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one group and the role it grants. Its member ids are listed for admins and the group's own members; anyone else gets the member count only. An app may not call it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.groups.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Group id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.groups.<a href="src/vergefold/groups/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a group and removes it from every member, who lose the role it granted. A group owns nothing, so nothing moves. Admins and the owner only; a group that grants `admin` is the owner's to delete. A group managed by your identity provider must be deleted there.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.groups.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Group id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.groups.<a href="src/vergefold/groups/client.py">update</a>(...) -> GroupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes a group's name, description, role or lead; a field left out keeps its value, and a `null` role or lead clears it. Changing the name, description or role is for admins and the owner only. A request that sends `lead` alone, a person's id, needs only the `groups:lead` scope, which an Editor or above holds; a caller without it gets 403, an inactive or unknown person 400. Setting `admin`, or changing a group that grants it, is the owner's. A group managed by your identity provider takes a role here, but its name and description are changed there; this call answers 409. So does a name another group in the workspace has, compared without case.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.groups.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Group id
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Markdown. Absent leaves it as it is; blank (`""`) clears it.
    
</dd>
</dl>

<dl>
<dd>

**lead:** `typing.Optional[str]` — The person who leads the group. Absent keeps it; `null` clears it, and your identity provider no longer sets it. Needs `groups:lead`.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — The role the group grants: a built-in role's name or a custom role's id. Absent leaves it as it is; `null` clears it. Changing it to or from `admin` is the owner's. A group your identity provider manages takes a role here too.
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[typing.List[str]]` — The data scopes this group's members reach, as on create. Absent leaves them as they are; `null` clears them, so the group reaches everything. An admin's to set or clear.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.groups.<a href="src/vergefold/groups/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this group in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the group may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.groups.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The group's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.groups.<a href="src/vergefold/groups/client.py">add_user</a>(...) -> GroupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a user to this group, so they hold the role it grants. Admins and the owner only; only the owner may change the owner's groups, or the members of a group that grants `admin`. A group managed by your identity provider answers 409; change its members there.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.groups.add_user(
    id="id",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Group id
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.groups.<a href="src/vergefold/groups/client.py">remove_user</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a user from this group; they lose the role it granted at their next request. Admins and the owner only; only the owner may change the owner's groups, or the members of a group that grants `admin`. A group managed by your identity provider answers 409; change its members there.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.groups.remove_user(
    id="id",
    user_id="user_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Group id
    
</dd>
</dl>

<dl>
<dd>

**user_id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## sources
<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">bulk_iam_templates</a>(...) -> BulkIamTemplatesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one role template pair per AWS account, covering the sources you can read that still wait for their role, plus any sources you name by id. It changes nothing, so it is safe to retry. Sources that need no role are listed as skipped, with the reason.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.bulk_iam_templates()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source_ids:** `typing.Optional[typing.List[str]]` — Source ids (`src-<16 hex>`), at most 100; duplicates render once.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">list</a>(...) -> PageSourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the sources you can read. On a source you cannot write, a value that can hold a credential is `[redacted]`. A filtered page may be short, even empty, while `next_cursor` is set.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — A case-insensitive substring of the source's name
    
</dd>
</dl>

<dl>
<dd>

**attached:** `typing.Optional[bool]` — Only the sources attached to a table (`true`), or the detached ones (`false`)
    
</dd>
</dl>

<dl>
<dd>

**provisioning_issues:** `typing.Optional[bool]` — Only the sources whose ingestion is not active yet (`true`), or those whose ingestion is (`false`)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">create</a>(...) -> SourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a source in your workspace. You need write access to sources. Source names must be unique in your workspace.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**enrichments:** `typing.Optional[typing.List[Enrichment]]` — The IP columns whose location and network fields ingestion fills from the workspace's GeoIP table. `{"ip": "src_endpoint.ip"}` fills the source's `src_endpoint.location.*` and `src_endpoint.autonomous_system.*` output columns where an event left them empty, and `src_endpoint.location.provider` with the table and version. Each IP column must be a `string` output column, and each entry must fill at least one declared column. Absent on a template source takes the template's.
    
</dd>
</dl>

<dl>
<dd>

**entities:** `typing.Optional[typing.List[EntityMapping]]` — The source's identifier columns and the entities they name: lines of an output column, an optional `when` condition, a `kind` and a VRL `name` expression. A column's lines are tried in order, and the first whose `when` holds names the entity. Nothing reads them since VF-1676. Each column must carry an observable tag on the table the source attaches to, which is the identifier's type. Absent on a template source takes the template's.
    
</dd>
</dl>

<dl>
<dd>

**ingestion:** `typing.Optional[IngestionSourceConfigInput]` 
    
</dd>
</dl>

<dl>
<dd>

**output_schema:** `typing.Optional[typing.List[OutputColumnDefInput]]` — The declared **output schema** (extraction mapping). Required for a custom (non-template) source; expanded from the template otherwise, and refused (400) when sent beside a `template_id`.
    
</dd>
</dl>

<dl>
<dd>

**reduction:** `typing.Optional[QueryText]` 
    
</dd>
</dl>

<dl>
<dd>

**routes:** `typing.Optional[typing.List[SourceRoute]]` — Event tables a **custom** source's rows go into (VF-1559): each route names an event table (`vf_auth`) and an optional VRL `when`; a row goes to the first route whose `when` holds, and a row no route takes goes to the attached table. A routed row's fields that are columns of the event table land in them, and every other field goes to `unmapped`. A route to a version table (`vf_entities`, `vf_identifiers`, `vf_relations`, `vf_permissions`, `vf_exposures`, `vf_software`) is refused, as is a column named like one the writer owns (`vf_writer_id`, the entity ids). The source must write a non-null timestamp `time`. At most 8 routes; refused on a source made from a template.
    
</dd>
</dl>

<dl>
<dd>

**seed_table:** `typing.Optional[SeedTableRequest]` 
    
</dd>
</dl>

<dl>
<dd>

**template_id:** `typing.Optional[str]` — Optional built-in template id (e.g. `aws_route53_dns`). When set, the api expands the template's `(mechanism, input_format)` + per-column extraction into the source's AWS pipeline + `output_schema`, and the source writes the template's table, named by its id: made with the template's first source, and the source is enabled on it at create (VF-1558). Absent, or `custom`, is a custom source.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">metrics_total</a>(...) -> SourceMetricsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the hourly ingestion metrics over a time range, added up across every source you can read whose table you read whole (a detached source is left out), and each of those sources' counts added up over the range. Both ends of the range are RFC 3339 timestamps and are included. The range may be at most 31 days. An hour in which no source received anything, and a source with nothing counted in it, are left out.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.metrics_total(
    from_="from",
    to="to",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**from:** `str` — Range start (RFC3339, inclusive)
    
</dd>
</dl>

<dl>
<dd>

**to:** `str` — Range end (RFC3339, inclusive)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">get</a>(...) -> SourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one source. You need read access to it. Without write access, a value that can hold a credential is `[redacted]`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a source and stops its ingestion. You need write access to the source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">update</a>(...) -> SourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes a source's settings or pipeline. You need write access to the source. If the source is attached, its output must still fit the table's columns.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**auto_add_extra_columns:** `typing.Optional[bool]` — On an attached source, add each field this edit writes that the table has no column for (a rollup's `vf_event_count`) as a nullable column, as attach's `auto_add_extra_columns` does. Needs `tables:write` on the table. Without it such a field is dropped on ingest and named in `warnings`.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Markdown. Absent leaves it as it is; blank (`""`) clears it.
    
</dd>
</dl>

<dl>
<dd>

**enrichments:** `typing.Optional[typing.List[Enrichment]]` — Replaces the `enrichments` section (see `CreateSourceRequest.enrichments`). `[]` removes it; absent leaves it as it is. Applies to what is ingested after the edit.
    
</dd>
</dl>

<dl>
<dd>

**entities:** `typing.Optional[typing.List[EntityMapping]]` — Replaces the `entities` section (see `CreateSourceRequest.entities`). `[]` removes it; absent leaves it as it is. Applies to what is ingested after the edit.
    
</dd>
</dl>

<dl>
<dd>

**ingestion:** `typing.Optional[IngestionSourceConfigInput]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**output_schema:** `typing.Optional[typing.List[OutputColumnDefInput]]` 
    
</dd>
</dl>

<dl>
<dd>

**quiet_after_hours:** `typing.Optional[int]` — Alert when the source has received no data for this many hours: 1 to 768 (32 days). `0` turns the alert off. Absent leaves the setting as it is.
    
</dd>
</dl>

<dl>
<dd>

**reduction:** `typing.Optional[QueryText]` 
    
</dd>
</dl>

<dl>
<dd>

**routes:** `typing.Optional[typing.List[SourceRoute]]` — Replaces the `routes` section (see `CreateSourceRequest.routes`). `[]` removes it; absent leaves it as it is. Applies to what is ingested after the edit.
    
</dd>
</dl>

<dl>
<dd>

**scope:** `typing.Optional[SourceScope]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this source in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the source may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The source's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">attach</a>(...) -> SourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts the source feeding the table you name; attaching is how a custom source is turned on. A built-in source (one made from a built-in template, or an AWS inventory source) never attaches: it writes its own table, and the call answers 409; enable it instead. You need write access to the source and to the table; a table you cannot read answers 404, like a missing one. The table must take its data from sources, and its columns must accept the source's output, or the call is refused with 409. Two attaches or schema edits landing on one table at once also answer 409 for all but the first; retry.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.attach(
    id="id",
    table_id="table_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**table_id:** `str` — The table this source will feed (must be source-fed — population kind `source`).
    
</dd>
</dl>

<dl>
<dd>

**auto_add_extra_columns:** `typing.Optional[bool]` — C5: add each extra source output field to the table as a nullable column instead of dropping it on ingest.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">detach</a>(...) -> SourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stops the source feeding its table; detaching is how a source is turned off. You need write access to the source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.detach(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">enable</a>(...) -> SourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Turns a built-in source (one made from a built-in template, or an AWS inventory source) back on after it was detached. It writes its own table, which Vergefold names: you name none, and this needs write access to the source only. A source you made from the `custom` template, or without a template, answers 409: attach it to a table instead. Enabling an enabled source changes nothing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.enable(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">get_eventbridge_setup</a>(...) -> EventBridgeSetupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the CloudFormation stack to deploy in your AWS account so that events reach this source: the forwarding rule and the source's own role, which Verify assumes before any event is accepted. Only EventBridge sources have one. You need read access to the source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.get_eventbridge_setup(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">freshness</a>(...) -> FreshnessResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reports how recently the source delivered data. Only sources that pull data on a schedule report freshness; any other source answers 404. You need read access to the source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.freshness(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">get_iam_template</a>(...) -> RoleTemplateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the IAM role to create in your AWS account so that Vergefold can read this source's data: its trust policy, its permissions, and a CloudFormation template. You need read access to the source. A source that needs no role in your account has no template.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.get_iam_template(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">metrics</a>(...) -> SourceMetricsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the source's ingestion metrics over a time range: one point per hour, and the source's counts added up over the range. Each carries the bytes received and the bytes kept after the source's reduction. Both ends of the range are RFC 3339 timestamps and are included, and the range may be at most 31 days. You need read access to the source. The counts are of the rows the source wrote, so they are empty when the source is detached.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.metrics(
    id="id",
    from_="from",
    to="to",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**from:** `str` — Range start (RFC3339, inclusive)
    
</dd>
</dl>

<dl>
<dd>

**to:** `str` — Range end (RFC3339, inclusive)
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">preview_reduction</a>(...) -> ReductionPreviewResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs a reduction over the newest rows of the source's table, up to the last 24 hours, and returns the rows and bytes before and after and an estimated monthly saving. It also lists the rules on the table that the reduction would change. Nothing is saved, and the reduction need not be. You need read access to the source and query access to its table. The bytes read count toward your plan's scanned bytes, as Explore's do.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, QueryText

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.preview_reduction(
    id="id",
    reduction=QueryText(
        text="text",
        vfql_version="vfql_version",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**reduction:** `QueryText` — The reduction's VFQL (see `CreateSourceRequest.reduction`), held to the same limits as a saved one. It may not be blank.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">rotate_secret</a>(...) -> SourceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the secret the source sends to the system it reads, such as an API token, and keeps everything else about its credential. The secret is stored encrypted and never shown again. A quarantined source is released, and it keeps reading from where it stopped. You need write access to the source. A source with no secret is refused with 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.rotate_secret(
    id="id",
    secret="secret",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**secret:** `str` — The new secret, such as an API token. It is stored encrypted and never shown again. At most 8192 bytes, with no control characters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.sources.<a href="src/vergefold/sources/client.py">verify</a>(...) -> SourceVerificationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks that Vergefold can read the source's data through the IAM role in your AWS account, and activates the source when it can. If verification fails, the 409 body names what to fix. Calling it again on an active source changes nothing. You need write access to the source.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.sources.verify(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Source id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## IdentityProviders
<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">list</a>(...) -> PageIdentityProviderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists your workspace's identity providers (SSO). Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">create</a>(...) -> IdentityProviderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a SAML or OIDC identity provider (SSO) to your workspace. Each of its domains must be verified in your workspace and not used by another identity provider. Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.create(
    domains=[
        "domains"
    ],
    name="name",
    protocol="saml",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**domains:** `typing.List[str]` — Verified email domains the IdP serves. Required non-empty. Each domain must already exist + be verified in the workspace's `/domains`; the handler also rejects overlaps with other IdpRecords in the same workspace so a given email domain routes to exactly one IdP.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**protocol:** `IdpProtocol` — Required.
    
</dd>
</dl>

<dl>
<dd>

**attribute_mappings:** `typing.Optional[AttributeMappings]` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**oidc:** `typing.Optional[OidcConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**saml:** `typing.Optional[SamlConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**scim:** `typing.Optional[ScimConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">saml_signing_certificate</a>() -> SamlSigningCertificateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the certificate your workspace signs SAML authentication requests with, as PEM. An identity provider that verifies signed requests needs it; turn on `sign_requests` only after giving it one. It is the same for every SAML provider in the workspace. Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.saml_signing_certificate()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">get</a>(...) -> IdentityProviderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one of your workspace's identity providers. Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Identity provider id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes an identity provider so it can no longer be used to sign in. Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Identity provider id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">patch</a>(...) -> IdentityProviderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes any of an identity provider's settings and updates sign-in to match. A field left out keeps its value. Domains, when given, follow the same rules as adding a provider. Workspace owners and admins only; while the provider manages a group that grants Admin, the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.patch(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Identity provider id
    
</dd>
</dl>

<dl>
<dd>

**attribute_mappings:** `typing.Optional[AttributeMappings]` 
    
</dd>
</dl>

<dl>
<dd>

**domains:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**oidc:** `typing.Optional[OidcConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**protocol:** `typing.Optional[IdpProtocol]` 
    
</dd>
</dl>

<dl>
<dd>

**saml:** `typing.Optional[SamlConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**scim:** `typing.Optional[ScimConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">test_connection</a>(...) -> IdpConnectionTestResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks what an identity provider publishes. For SAML, its metadata (fetched from `metadata_url`, or the inline document) must name an `entityID`. For OIDC, the issuer's discovery document must be served and name the same issuer. A failed check answers 200 with `success: false` and a message. Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.test_connection(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Identity provider id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">rotate_scim_bearer</a>(...) -> ScimBearerRotationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new SCIM bearer token for an identity provider and returns it once; it is never shown again. The previous token stops working at once. SCIM must already be turned on for the identity provider. Workspace owners and admins only; while the identity provider manages a group that grants Admin, the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.rotate_scim_bearer(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Identity provider id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.identity_providers.<a href="src/vergefold/identity_providers/client.py">sync</a>(...) -> IdentityProviderResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Re-applies an identity provider's saved settings to sign-in and records when that last succeeded. Workspace owners and admins only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.identity_providers.sync(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Identity provider id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## incidents
<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">list</a>(...) -> PageIncidentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The workspace's incidents, a page at a time, each page newest first. Follow `next_cursor` until it is null. Each shows whether it is open or closed, who closed it and when, its severity, and who it is assigned to, with people named as they are now. Send `linked_kind` and `linked_id` together to list only the incidents one alert, notebook or rule is part of; you must be able to open that resource. A filtered page may be short, even empty, while `next_cursor` is set. There is no search by title: a title is stored encrypted, so search the pages you read. Each incident lists its tags in `tags`; `tag` keeps the incidents that hold every one named.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**linked_kind:** `typing.Optional[str]` — `alert`, `notebook` or `rule`. Goes with `linked_id`
    
</dd>
</dl>

<dl>
<dd>

**linked_id:** `typing.Optional[str]` — The linked resource's id. Goes with `linked_kind`
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[IncidentStatus]` — Only the open or only the closed incidents
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[IncidentSeverity]` — Only the incidents of this severity
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Repeatable; every one must match: `team` or `team:payments`, lowercase. `vf_scope:eu` matches an incident scoped `eu`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">create</a>(...) -> IncidentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Opens an incident. It belongs to the workspace, and your role must let you change incidents. Its `severity` is `high`, `medium` or `low`, and `medium` when you send none. An incident cannot be deleted later, only closed. `tags` sets its tags of ours (at most 20).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.create(
    title="title",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**title:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — What the incident is about, as Markdown.
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[IncidentSeverity]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[Tags]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">get</a>(...) -> IncidentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one incident: whether it is open or closed, who closed it and when, its severity, and who it is assigned to, with people named as they are now.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">update</a>(...) -> IncidentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the fields you send. Setting `status` closes the incident, recording you and the time, or reopens it; sending the status it has changes nothing. Closing is how an incident ends: it cannot be deleted. `severity` sets it to `high`, `medium` or `low`. `assignee_id` assigns it to an active person of the workspace; `null` unassigns it, and anyone else is a 400. `tags` replaces the whole set (`[]` clears it; at most 20, no `vf_` key); only someone who may change incidents sets it, a participant cannot.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**assignee_id:** `typing.Optional[str]` — The person to hold the incident: the user id of an active person of the workspace. Absent leaves it as it is; `null` clears it. Anyone else is a 400.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — The incident's new description, as Markdown. Absent leaves it as it is; blank (`""`) clears it.
    
</dd>
</dl>

<dl>
<dd>

**participants:** `typing.Optional[Participants]` 
    
</dd>
</dl>

<dl>
<dd>

**severity:** `typing.Optional[IncidentSeverity]` 
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[IncidentStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[Tags]` 
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this incident in the past year, newest first, a page at a time, from the audit log. Anyone who can read the incident may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The incident's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">alert_get</a>(...) -> AlertResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

One alert that is linked to the incident, as `GET /alerts/{id}` shows it, for someone who may read the incident. It also opens to a participant of the incident, who may not read alerts otherwise. An alert that is not linked to this incident, or that you may not read, is 404. A participant's answer has no `investigation`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.alert_get(
    id="id",
    alert_id="alert_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**alert_id:** `str` — Alert id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">assignable_users</a>(...) -> PageIncidentPersonResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The workspace's people whose accounts can sign in, by user id and current name. You need write access to the incident.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.assignable_users(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">comment_list</a>(...) -> IncidentCommentsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The comments on the incident, newest first, `limit` a page (50 when absent), each with its author named as they are now. A comment that was edited shows when in `edited_at`. A redacted comment has empty text, and shows who redacted it and when in `redacted_by` and `redacted_at`. Follow `next_cursor` until it is null: the page after a full one may be empty.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.comment_list(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">comment_create</a>(...) -> IncidentCommentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a comment, written as you. Only you can change its text later, and nobody can remove it; a workspace admin or the owner can redact it. You need write access to the incident.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.comment_create(
    id="id",
    markdown="markdown",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**markdown:** `str` — The comment's text, as Markdown.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">comment_update</a>(...) -> IncidentCommentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the text of a comment you wrote. Only its author can: the same person, or the same app. You also need write access to the incident. Who wrote the comment and when stay as they were, and `edited_at` shows when it last changed. Sending the text it already has changes nothing. A comment cannot be removed, and a redacted comment cannot be edited.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.comment_update(
    id="id",
    comment_id="comment_id",
    markdown="markdown",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**comment_id:** `str` — The comment's id
    
</dd>
</dl>

<dl>
<dd>

**markdown:** `str` — The comment's new text, as Markdown.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">comment_redact</a>(...) -> IncidentCommentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a comment's text and keeps the comment, which then shows who redacted it and when. Use it when a comment holds something that must not stay, such as a pasted secret. Only a workspace admin or the owner can, from their own sign-in in the browser or the mobile app, or with a token exchanged from that sign-in. An app or an agent cannot. You also need write access to the incident. A redacted comment cannot be edited. Redacting a comment that is already redacted changes nothing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.comment_redact(
    id="id",
    comment_id="comment_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**comment_id:** `str` — The comment's id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">link_list</a>(...) -> IncidentLinksResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The alerts, notebooks, rules and external links related to the incident, `limit` links a page (50 when absent). Each resource you may open comes with its title as it is now. `not_shown` counts the page's links to resources you may not open or that no longer exist. Follow `next_cursor` until it is null: a page may show nothing while more remain. The cursor works only for you, on this incident.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.link_list(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">link_add</a>(...) -> IncidentLinkRefResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds an alert, a notebook or a rule you may open, by `id`, or an external link by `url` and `title`. Adding a resource that is already related changes nothing. You need write access to the incident.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.link_add(
    id_path_param="id",
    kind="alert",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id_path_param:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**kind:** `LinkKind` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**notebook_id:** `typing.Optional[str]` — The notebook a `cell` is in. `cell` only.
    
</dd>
</dl>

<dl>
<dd>

**occurred_at:** `typing.Optional[str]` — When what it shows happened, RFC 3339. Optional, for any kind: the incident's timeline places the link at this time.
    
</dd>
</dl>

<dl>
<dd>

**title:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**url:** `typing.Optional[str]` — `http` or `https`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">link_remove</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes one entry from the incident's related resources. The resource itself is not touched. Removing an entry that is not there succeeds. You need write access to the incident. Answers 204 with no body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.link_remove(
    id="id",
    kind="kind",
    link_id="link_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**kind:** `str` — `alert`, `notebook`, `rule`, `cell` or `external`
    
</dd>
</dl>

<dl>
<dd>

**link_id:** `str` — The related resource's id; for an external link, the link's id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.incidents.<a href="src/vergefold/incidents/client.py">timeline</a>(...) -> IncidentTimelineResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

What happened, oldest first: the related resources that say when what they show happened (at the time their link gives, or an alert with none at its first sighting), the comments, and the incident's changes, `limit` entries a page (50 when absent). A related resource you may not open is counted in `not_shown` and left off. Changes older than a year are not shown. The cursor works only for you, on this incident.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.incidents.timeline(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Incident id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## templates
<details><summary><code>client.templates.<a href="src/vergefold/templates/client.py">list_deserializers</a>() -> PageDeserializerResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the data formats a custom source (one not built from a template) can parse, in one page (`next_cursor` is always null). Any person on the security team may call this; a Member may not.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.templates.list_deserializers()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.templates.<a href="src/vergefold/templates/client.py">list</a>() -> PageTemplateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every built-in source template, in one page (`next_cursor` is always null: the catalog is built in and small). Any person on the security team may call this; a Member may not.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.templates.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.templates.<a href="src/vergefold/templates/client.py">get</a>(...) -> TemplateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one built-in source template by id. Any person on the security team may call this; a Member may not.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.templates.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Template id, e.g. `aws_cloudtrail`, `custom`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Integrations
<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">connect_start</a>(...) -> StartConnectResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts connecting a Slack integration by OAuth and returns the vendor's consent page to send the person to. The integration is made when that person completes the connect within 10 minutes. The consent page asks only for the scopes the requested grants need. You need permission to write integrations.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, IntegrationGrant

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.connect_start(
    grants=[
        IntegrationGrant(
            action="send_message",
            resource="resource",
        )
    ],
    key="key",
    kind="slack",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**grants:** `typing.List[IntegrationGrant]` — At least one. The consent page asks for these pairs' scopes and no others.
    
</dd>
</dl>

<dl>
<dd>

**key:** `str` — The integration's key, as `POST /integrations` takes it: required, unique in the workspace, fixed once set.
    
</dd>
</dl>

<dl>
<dd>

**kind:** `ConnectKind` 
    
</dd>
</dl>

<dl>
<dd>

**group_alerts:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**integration_id:** `typing.Optional[str]` — Reconnect this existing integration instead of making a new one: the way to grant a pair whose action needs a vendor scope the integration does not hold. The completion replaces its token and its grants with `grants`, and keeps everything else. It must be a Slack integration in the same Slack workspace, or a Teams integration (which installs our bot in its own team again), `key` must be its key, and the person needs may write integrations. The other fields are not read.
    
</dd>
</dl>

<dl>
<dd>

**min_severity:** `typing.Optional[AlertSeverity]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**recipient_group_id:** `typing.Optional[str]` — As `POST /integrations` takes it.
    
</dd>
</dl>

<dl>
<dd>

**team:** `typing.Optional[str]` — For `kind: teams`, the team to install our bot in: the team's link (in Teams, the team's `...` menu, then *Get link to team*) or its id. Required for a new Teams connect; refused for Slack. A reconnect keeps the integration's own team and does not read it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">connect_complete</a>(...) -> IntegrationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Completes a connect you started, with the `code` and `state` the vendor sent back, and creates the integration. Only the person who started the connect can complete it, once, within 10 minutes. The vendor's token is stored encrypted and never returned.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.connect_complete(
    code="code",
    state="state",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**code:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**state:** `str` — `<slug>.<nonce>`, as the consent URL carried it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">list_types</a>() -> PageIntegrationTypeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every type of integration and what it can do in each direction: the sources that read through it, whether rules can deliver alerts to it, its playbook actions and the actions it can be granted. A type with a `connect_kind` is connected through the vendor's consent page (`POST /integration-connects`); any other is created with `POST /integrations`. One page: `next_cursor` is always null. Any person on the security team may call this; a Member may not.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.list_types()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">list</a>(...) -> PageIntegrationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the workspace's integrations, when your role reads them: AWS accounts, HTTPS webhooks, email to a group's members, and the rest, which rules send their alerts to and sources read through. With `aws_in_workspace`, the owner gets every AWS integration in the workspace instead.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**aws_in_workspace:** `typing.Optional[bool]` — Only the AWS integrations: what the owner may name for the storage key and a workspace export. The owner's alone; anyone else is refused
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">create</a>(...) -> IntegrationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates an AWS account, HTTPS webhook or email integration that rules can send alerts to. A rule sends to an AWS account by naming an SNS topic in it beside the integration (`alerting.resources`). It belongs to the workspace, and you need permission to write integrations. `recipient_group_id` names the group it delivers to: an email integration mails that group's active members and needs one, and `group_alerts` sends it that group's alerts. The group grants nothing, but only its members, or an admin or the owner under break-glass, may name it: anyone else gets a 403.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.create(
    key="key",
    kind="aws",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CreateIntegrationRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">get</a>(...) -> IntegrationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one integration. You need permission to read integrations.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Integration id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">update</a>(...) -> IntegrationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the integration's settings with the body, except three that an absent value keeps: the recipient group (an empty string clears it), a webhook's URL and its signing secret (an empty one keeps it too), and the grants. You need permission to write integrations. If the integration is left with a recipient group after the write (an edit that keeps or sets one), you must be on that group or be under break-glass; anyone may clear the group, which is also how an integration whose group was deleted is edited.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.update(
    id="id",
    key="key",
    kind="aws",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Integration id
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateIntegrationRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the integration. While any rule sends alerts to it, or any source or external table reads through it, the delete is refused with 409 and the message names them.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Integration id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this integration in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the integration may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The integration's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">federation_template</a>(...) -> FederationTemplateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Renders the CloudFormation template, and its Terraform twin, that lets Vergefold read an AWS integration's data with your own Athena: a role, and an Athena workgroup, results bucket and Glue database in each region. The role may read what you name here, plus that Glue database and the results buckets, which it may also write, and may call `lakeformation:GetDataAccess`. Nothing is stored, so each request names all of it. Webhook and email integrations have no AWS role and answer 400.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.federation_template(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Integration id
    
</dd>
</dl>

<dl>
<dd>

**glue_databases:** `typing.Optional[typing.List[str]]` — The Glue databases whose metadata may be read.
    
</dd>
</dl>

<dl>
<dd>

**kms_key_arns:** `typing.Optional[typing.List[str]]` — The KMS keys the data is encrypted with.
    
</dd>
</dl>

<dl>
<dd>

**s3locations:** `typing.Optional[typing.List[str]]` — Where the data is: each a bucket name or `bucket/prefix`.
    
</dd>
</dl>

<dl>
<dd>

**security_lake_databases:** `typing.Optional[typing.List[SecurityLakeDatabase]]` — Security Lake databases, which are also granted `SELECT` through Lake Formation.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">federation_verify</a>(...) -> FederationVerificationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assumes the federation role in one region, reads the Athena workgroup, and writes and reads a small object in the results bucket, which expires it after a day. You need permission to write the integration. Nothing is stored.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.federation_verify(
    id="id",
    region="region",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Integration id
    
</dd>
</dl>

<dl>
<dd>

**region:** `str` — The region whose stack to check.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">iam_template</a>(...) -> IntegrationIamTemplateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the stack to deploy in the integration's AWS account: the identity provider if the account lacks it, a role Vergefold assumes to verify the connection, which grants nothing, and a role that may publish only to the SNS topics you list in the stack's `SnsTopicArns` parameter. Webhook and email integrations need no role and answer 400.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.iam_template(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Integration id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.integrations.<a href="src/vergefold/integrations/client.py">verify</a>(...) -> IntegrationVerificationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Assumes an AWS integration's verify role, asks Slack whether a Slack integration's token works, or sends a signed test request to a webhook, and reports whether it got through. An AWS integration's verify publishes nothing, and a Slack one posts nothing: a topic or a channel is named by the rule that sends to it. A Splunk one reads the token's account and answers the indexes its roles may search. You need permission to write the integration. Nothing is stored; the response is the result. Email integrations have nothing to verify and answer 400.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.integrations.verify(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Integration id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Tables
<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">security_lake_table_list</a>(...) -> SecurityLakeTablesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reads the Region's Security Lake Glue database under the integration's federation role, and says of each table which source it holds. You need use of the integration. Nothing is stored.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.security_lake_table_list(
    id="id",
    region="region",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Integration id
    
</dd>
</dl>

<dl>
<dd>

**region:** `str` — The AWS Region whose Security Lake database is read
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">security_lake_create</a>(...) -> TableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes two tables: `<name>_raw`, an external table over the Security Lake table, and `<name>`, a view giving its rows the `aws_security_lake` columns. Answers the view. Sending the same request again finishes or answers what the first one made. You need write access to tables and use of the integration.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.security_lake_create(
    integration_id="integration_id",
    name="name",
    region="region",
    table="table",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integration_id:** `str` — The AWS integration whose federation role reads the table.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — The view's name, `custom_` and letters, digits and `_`. The external table under it is `<name>_raw`.
    
</dd>
</dl>

<dl>
<dd>

**region:** `str` — The table's Region.
    
</dd>
</dl>

<dl>
<dd>

**table:** `str` — The table's name in Security Lake's Glue database.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">list</a>(...) -> PageTableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the tables you can read, and the `_all` views over event tables, grouped by name range: built-in tables, class views (an event table's `_all` view, `vf_auth_all`; the range keeps its name), custom tables, then the other platform tables (`vf_geoip`, `vf_threat_intel`). A system table in any range (the event tables, `vf_entities`, `vf_identifiers`, `vf_relations`, `vf_permissions`, `vf_exposures`, `vf_software`) is listed to admins only. Each range is ordered by name, or by `sort`. Query results are not tables here: read them from their query.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — A case-insensitive substring of the table's name
    
</dd>
</dl>

<dl>
<dd>

**population:** `typing.Optional[PopulationKind]` — Only the tables this fills: `source`, `rule`, `query` or `external`
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[TableKind]` — Only `event` or only `lookup` tables
    
</dd>
</dl>

<dl>
<dd>

**range:** `typing.Optional[TableRange]` — Only one name range: `built_in`, `class_view`, `custom` or `platform`
    
</dd>
</dl>

<dl>
<dd>

**sort:** `typing.Optional[TableSort]` — Order each range by a usage number you see: `rows`, `size`, `last_ingested` or `cost`. Tables whose number is unknown come last in their range, ties by id. Absent: by name
    
</dd>
</dl>

<dl>
<dd>

**order:** `typing.Optional[SortOrder]` — With `sort`: `desc` (the default) or `asc`
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">create</a>(...) -> TableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a table in your workspace. You need write access to tables. Table names must be unique in your workspace. An external table (`population.kind: external`) also needs use of its integration: its columns are read from the remote table, which `s3_prefix` (or, over a `gcp` integration, `gcs_prefix`) creates first from your files.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.Optional[typing.List[ColumnDef]]` — Storage columns (`name` / `data_type` / `nullable` / `description`). No extraction VRL — that lives on the source's `output_schema`. Leave out for an `external` table: its columns are the remote table's.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**gcs_prefix:** `typing.Optional[GcsPrefixLocator]` 
    
</dd>
</dl>

<dl>
<dd>

**kind:** `typing.Optional[TableKind]` — `event` (default) or `lookup`. Immutable after create.
    
</dd>
</dl>

<dl>
<dd>

**max_versions:** `typing.Optional[int]` — Lookup-table version retention (1–30, default 1). Ignored for `event`.
    
</dd>
</dl>

<dl>
<dd>

**observables:** `typing.Optional[typing.List[ObservableTag]]` — Where the table holds values to index for `search` and the pivot: a path (`src_endpoint.ip`, `resources[].uid`) and its kind each. At most 32 unless your workspace's limit was changed, each path naming a column, or a path into or through a `json` one.
    
</dd>
</dl>

<dl>
<dd>

**population:** `typing.Optional[PopulationConfig]` — What fills this table, or `external` for a table whose rows stay in your own system. Attached sources require `kind: source`. Defaults to `{kind: source}`.
    
</dd>
</dl>

<dl>
<dd>

**s3prefix:** `typing.Optional[S3PrefixLocator]` 
    
</dd>
</dl>

<dl>
<dd>

**term_index_excluded:** `typing.Optional[typing.List[str]]` — Columns left out of the term index that `has` and `* has` read. Every other string, json and string_array column is indexed, `unmapped` included. Each must name a column of one of those types. Leave out a column that is never searched and only costs, such as a large encoded blob.
    
</dd>
</dl>

<dl>
<dd>

**workspace_lookup:** `typing.Optional[bool]` — Make a workspace lookup table: a lookup table for the whole workspace, such as an asset list. Admins only. Every SOC role reads all of its rows. Only an admin changes or deletes it, attaches or changes the source that loads it, or changes the integration that source reads through. It needs `kind: lookup`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">get</a>(...) -> TableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one table. You need read access to it. A table you may not see answers 404, as if it did not exist. An `_all` view's id is its name (`vf_auth_all`): it answers with `members`, the tables a query of it reads for you, and 404 when you may query none.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Table id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a table and the data it holds. You need write access to the table. Built-in tables cannot be deleted, a table with attached sources cannot be deleted until they are detached, and a table a rule fills cannot be deleted while the rule exists.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Table id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">update</a>(...) -> TableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes a table's description, columns or settings. You need write access to the table. A table keeps its name. A custom table's columns only grow: a column is never removed or retyped; rename one with `POST /tables/{id}/column-renames`, retire one with `deprecate_columns` and bring it back with `restore_columns`. A built-in table's columns are never changed. A change that would break a source attached to the table is refused with 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Table id
    
</dd>
</dl>

<dl>
<dd>

**columns:** `typing.Optional[typing.List[ColumnDef]]` — The table's columns, whole, and **add-only**: every stored column, in its place, with its name, type and nullability, then any new ones. A required column may become nullable; a nullable one never becomes required. To retire a column, deprecate it (`deprecate_columns`). Refused on a built-in table, whose columns only Vergefold changes.
    
</dd>
</dl>

<dl>
<dd>

**deprecate_columns:** `typing.Optional[typing.List[ColumnDeprecation]]` — Deprecate these columns, applied after `columns`: nothing new is written to one, its name keeps reading its old values, and once the workspace's retention window has passed it is emptied and its name is never reused. A column added in the same request may be named as the replacement. Custom tables only, never a view. A required column becomes nullable when deprecated.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Markdown. Absent leaves it as it is; blank (`""`) clears it.
    
</dd>
</dl>

<dl>
<dd>

**max_versions:** `typing.Optional[int]` — Change lookup-table version retention (1–30). `kind` is intentionally absent — it's immutable after create.
    
</dd>
</dl>

<dl>
<dd>

**observables:** `typing.Optional[typing.List[ObservableTag]]` — Replaces the observable tags **whole**. Checked against the columns the table has after this update.
    
</dd>
</dl>

<dl>
<dd>

**population:** `typing.Optional[PopulationConfig]` 
    
</dd>
</dl>

<dl>
<dd>

**restore_columns:** `typing.Optional[typing.List[str]]` — Restore these deprecated columns, applied after `deprecate_columns`: writes to them resume. An emptied column cannot be restored.
    
</dd>
</dl>

<dl>
<dd>

**term_index_excluded:** `typing.Optional[typing.List[str]]` — Replaces the columns left out of the term index that `has` and `* has` read **whole**. Checked against the columns the table has after this update. Every other string, json and string_array column is indexed, `unmapped` included. Each must name a column of one of those types. Leave out a column that is never searched and only costs, such as a large encoded blob.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this table in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the table may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The table's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">column_rename</a>(...) -> TableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Renames a custom table's column in place. You need write access to the table. The column keeps its type and all its data, the old name stays reserved on the table and keeps working in queries that name it, and `*` shows the new name. A source that writes the old name keeps writing the column. Sending the same rename again answers 200 and finishes any step that failed. A view, an external table, a deprecated column, a `vf_` or `__vf_` name and a new name the table holds, held before or retired are refused with 400; a built-in table with 403 (400 under break-glass); a system or managed table, or an attached source that outputs both names, with 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.column_rename(
    id="id",
    from_="from",
    to="to",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Table id
    
</dd>
</dl>

<dl>
<dd>

**from:** `str` — The column's current name.
    
</dd>
</dl>

<dl>
<dd>

**to:** `str` — The new name: letters, digits and `_`, not starting with a digit, in segments joined by `.`. A name the table holds, held before or emptied is refused.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">explore</a>(...) -> ExploreTableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the newest events of a table inside a time range, newest first. On a table that stores data no query is started; on an external table each page runs one query in your AWS Athena. The query names this table and may only filter it (`where`), choose columns (`project`) and cap the total (`take`). Anything else is refused with a `not_row_level` diagnostic: run it as a query instead. A page may be short, or empty, while `next_cursor` is set; pass the cursor back with the same query and time range to read on, until it is null. The bytes read count toward your plan's scanned bytes. You need query access to the table.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, QueryText, TimeWindow

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.explore(
    id="id",
    query=QueryText(
        text="text",
        vfql_version="vfql_version",
    ),
    time_range=TimeWindow(
        from_="from",
        to="to",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Table id
    
</dd>
</dl>

<dl>
<dd>

**query:** `QueryText` — VFQL naming this table, with only `where`, `project` and `take` stages. The text is at most 16 KiB (a fixed cap, below a query's).
    
</dd>
</dl>

<dl>
<dd>

**time_range:** `TimeWindow` — The event times to read: `from` is included, `to` is not.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`, with the same `query` and `time_range` it was returned for.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Events per page, 1 to 200. 50 when left out.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">rules</a>(...) -> PageTableRuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the rules whose query reads this table, a page at a time. Only rules you can read are listed. You need read access to the table. Follow `next_cursor` until it is null; a page may be short while it is set.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.rules(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Table id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">schema_refresh</a>(...) -> TableResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Reads the remote table's schema again. You need write access to the table and use of its integration. A new column is added, a column the remote table no longer has is retired and its name never reused, and a changed column type is refused. `warnings` names each remote column left out.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.schema_refresh(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Table id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.tables.<a href="src/vergefold/tables/client.py">versions</a>(...) -> PageTableVersionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the stored versions of a lookup table, newest first, a page at a time. You need read access to the table. Follow `next_cursor` until it is null.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.tables.versions(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Table id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## invitations
<details><summary><code>client.invitations.<a href="src/vergefold/invitations/client.py">lookup_by_token</a>(...) -> InvitationLookupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows who an invitation is for and when it expires, using the secret from the emailed link. No sign-in is needed, and you must be signed out. An invitation that is unknown, used, cancelled or expired answers 403.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.invitations.lookup_by_token(
    invitation="invitation",
    secret="secret",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**invitation:** `str` — The invitation reference from the emailed link. The secret goes in the request body, never the path.
    
</dd>
</dl>

<dl>
<dd>

**secret:** `str` — The random secret from the emailed link's fragment. Possession of it is what authorizes the lookup.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invitations.<a href="src/vergefold/invitations/client.py">redeem</a>(...) -> RedeemedInvitationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Accepts an invitation using the secret from the emailed link, creates the account, and returns a one-time token for choosing a password. No sign-in is needed, and you must be signed out. An invitation that is unknown, used, cancelled or expired answers 403.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.invitations.redeem(
    invitation="invitation",
    secret="secret",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**invitation:** `str` — The invitation reference from the emailed link. The secret goes in the request body, never the path.
    
</dd>
</dl>

<dl>
<dd>

**secret:** `str` — The random secret from the emailed link's fragment — the credential. See [`InvitationLookupRequest`] for why it travels in the body.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invitations.<a href="src/vergefold/invitations/client.py">list</a>(...) -> PageInvitationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every invitation in the workspace in one page. Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.invitations.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invitations.<a href="src/vergefold/invitations/client.py">create</a>(...) -> CreatedInvitationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Emails an invitation link that is valid for 24 hours. Admins and the owner only; only the owner may invite an admin, and nobody can invite an owner. Once your workspace has verified domains, the email must be in one of them unless the owner allows outside invitations. An address has at most one pending invitation: inviting it again answers 409 with the pending invitation's `invitation_id`; cancel that one to invite again. If the email cannot be sent, the invitation is cancelled and the error returned, so you can retry at once.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.invitations.create(
    email="email",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` — The invitee's email address. At most 254 characters.
    
</dd>
</dl>

<dl>
<dd>

**group_ids:** `typing.Optional[typing.List[str]]` — The groups the invitee joins on redemption. At most 100.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — The invitee's display name. Set by the inviter only — the invitee confirms nothing and sets only a password. At most 100 characters.
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — `"member"`, `"viewer"`, `"analyst"`, `"editor"` or `"admin"`. Defaults to member, the least role, if unset; only the owner may invite an admin.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.invitations.<a href="src/vergefold/invitations/client.py">cancel</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Cancels a pending invitation so its link stops working. Admins and the owner only. An invitation that is no longer pending answers 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.invitations.cancel(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Invitation id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## LineDelegations
<details><summary><code>client.line_delegations.<a href="src/vergefold/line_delegations/client.py">of</a>(...) -> PageLineDelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every delegation `head` made, ended or not, so an admin can find one to end. Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.line_delegations.of(
    head="head",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**head:** `str` — The person whose delegations to list: their person id.
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.line_delegations.<a href="src/vergefold/line_delegations/client.py">admin_revoke</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The delegator or an admin (Cedar decides); any other caller gets 404.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.line_delegations.admin_revoke(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Delegation id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.line_delegations.<a href="src/vergefold/line_delegations/client.py">list</a>(...) -> PageLineDelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns your delegations that have not ended, including one whose person is no longer below you, so you can end it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.line_delegations.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.line_delegations.<a href="src/vergefold/line_delegations/client.py">create</a>(...) -> LineDelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Records that someone below you on your reporting line may see your line until a date at most 90 days away; it takes effect when the reporting-line views ship. You delegate only your own line, and a person you delegated to cannot delegate it on. People who are not on a reporting line delegate nothing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.line_delegations.create(
    delegate="delegate",
    until="until",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**delegate:** `str` — The person's id, from your reporting line (`vf-people`): someone below you.
    
</dd>
</dl>

<dl>
<dd>

**until:** `str` — When it ends (RFC 3339): in the future, at most 90 days from now.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.line_delegations.<a href="src/vergefold/line_delegations/client.py">received</a>(...) -> PageLineDelegationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the reporting lines delegated to you that are still in force.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.line_delegations.received()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.line_delegations.<a href="src/vergefold/line_delegations/client.py">revoke</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

`DELETE /users/me/line-delegations/{id}`
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.line_delegations.revoke(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Delegation id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ManagedWorkspaces
<details><summary><code>client.managed_workspaces.<a href="src/vergefold/managed_workspaces/client.py">list</a>() -> PageManagedWorkspaceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the workspaces this one works as their service provider that you may see, with what each last reported: open alerts by severity, open incidents, unhealthy sources, when data last arrived, and usage against its limits. Counts only, never an alert or an event. Owners and admins see every one; anyone else sees those whose delegation names one of their groups. A workspace that works no other, offered or active, has no such list: `404`.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.managed_workspaces.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Notebooks
<details><summary><code>client.notebooks.<a href="src/vergefold/notebooks/client.py">list</a>(...) -> PageNotebookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every notebook you may read, optionally only those in one folder, or in none. A filtered page may be short, even empty, while `next_cursor` is set.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.notebooks.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**folder_id:** `typing.Optional[str]` — Filter by folder id
    
</dd>
</dl>

<dl>
<dd>

**top_level:** `typing.Optional[bool]` — Only the notebooks in no folder (`true`), or those in one (`false`)
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — A case-insensitive substring of the notebook's name
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notebooks.<a href="src/vergefold/notebooks/client.py">create</a>(...) -> NotebookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a notebook in your workspace. You need write access to notebooks. A `folder_id` must name a folder you can edit.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.notebooks.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**folder_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notebooks.<a href="src/vergefold/notebooks/client.py">get</a>(...) -> NotebookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one notebook: its name, folder and the ids of its cells, in order.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.notebooks.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notebooks.<a href="src/vergefold/notebooks/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a notebook and its cells. You need write access to it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.notebooks.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notebooks.<a href="src/vergefold/notebooks/client.py">update</a>(...) -> NotebookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the fields you send. `folder_id` moves it into a folder you can edit; `null` moves it to the top level. To change the order of its cells, move them one at a time (`POST /notebooks/{notebook_id}/cells/{id}/moves`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.notebooks.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**folder_id:** `typing.Optional[str]` — The folder to move it into, one you may write. Absent leaves it where it is; `null` moves it to the top level.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**parameters:** `typing.Optional[typing.List[NotebookParameter]]` — Replacement list of the notebook's parameters, in the order their inputs show; `[]` removes them all. Absent leaves them as they are.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notebooks.<a href="src/vergefold/notebooks/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this notebook in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the notebook may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.notebooks.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The notebook's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notebooks.<a href="src/vergefold/notebooks/client.py">channel_token</a>(...) -> ChannelTokenResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns a token to subscribe to the notebook's live changes for the current five-minute window, the channel it is for and where to connect. Ask for a new one when it expires. You need read access to the notebook.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.notebooks.channel_token(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.notebooks.<a href="src/vergefold/notebooks/client.py">duplicate</a>(...) -> NotebookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes a copy of a notebook you can read and returns the copy. You need write access to notebooks. Its cells show the original's results. A notebook with more than 99 cells cannot be copied.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.notebooks.duplicate(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Cells
<details><summary><code>client.cells.<a href="src/vergefold/cells/client.py">list</a>(...) -> PageCellResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every cell in a notebook you may read, VFQL and Markdown: its type, its source and version, who wrote and last edited it, named as they are now, and for a VFQL cell its latest run's id.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.cells.list(
    notebook_id="notebook_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notebook_id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cells.<a href="src/vergefold/cells/client.py">create</a>(...) -> CellResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a VFQL cell, or a Markdown cell with `type: "markdown"`, before the cell `before` names (the first cell is the top) or at the end. You need to be able to edit the notebook. The source is stored exactly as sent and is not run, up to 32 KiB a cell and 1 MiB a notebook. By default a notebook holds up to 500 cells.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.cells.create(
    notebook_id="notebook_id",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notebook_id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — The cell to insert the new one before: the first cell puts it at the top. Absent appends it at the end. A cell that is not in the notebook is a 400.
    
</dd>
</dl>

<dl>
<dd>

**display:** `typing.Optional[CellDisplay]` 
    
</dd>
</dl>

<dl>
<dd>

**id:** `typing.Optional[str]` — The new cell's id, when the caller mints it so it can use the cell before this call answers: `cell-` and 16 random lowercase hex. Absent, the server mints one. A create naming a cell this notebook already has writes nothing and answers that cell as it is stored now, so a retry is safe; the rest of its body is not applied. An id another notebook's cell has is a 409.
    
</dd>
</dl>

<dl>
<dd>

**last_query_id:** `typing.Optional[str]` — A VFQL cell's run, so the "Save as notebook" flow can mint a cell already linked to the query it just ran: the id `POST /queries` returned. A Markdown cell refuses it.
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[str]` — The cell's VFQL or Markdown, stored and returned exactly as sent and never run by this call; empty if omitted. At most 32 KiB (32768 bytes) of UTF-8, no control characters but tab, line feed and carriage return, no characters that override the direction text reads in, and a notebook holds at most 1 MiB of source and, by default, 500 cells.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[CellType]` 
    
</dd>
</dl>

<dl>
<dd>

**width:** `typing.Optional[CellWidth]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cells.<a href="src/vergefold/cells/client.py">get</a>(...) -> CellResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one cell from a notebook you may read, naming who wrote and last edited it as they are named now.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.cells.get(
    notebook_id="notebook_id",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notebook_id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Cell id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cells.<a href="src/vergefold/cells/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a cell from a notebook you can edit. Its source cannot be restored. 409 when someone else holds the cell's lock.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.cells.delete(
    notebook_id="notebook_id",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notebook_id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Cell id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cells.<a href="src/vergefold/cells/client.py">update</a>(...) -> CellResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes only the fields you send; you need to be able to edit the notebook. New source is saved without running and must come with the `source_version` you started from: if the cell was saved since, the answer is 409 and nothing is saved, so read it again. Changing a VFQL cell to Markdown clears its output and its chart.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.cells.update(
    notebook_id="notebook_id",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notebook_id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Cell id
    
</dd>
</dl>

<dl>
<dd>

**display:** `typing.Optional[CellDisplay]` 
    
</dd>
</dl>

<dl>
<dd>

**last_query_id:** `typing.Optional[str]` — A VFQL cell's run, set by the app's execute flow (`POST /queries`, then this): the id that call returned. A Markdown cell refuses it.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[str]` — The new source, saved without running. Requires `source_version`.
    
</dd>
</dl>

<dl>
<dd>

**source_version:** `typing.Optional[int]` — The `source_version` your source started from. A save whose version is behind the cell's answers 409 and saves nothing: read the cell again. A rename or a type change does not move it.
    
</dd>
</dl>

<dl>
<dd>

**type:** `typing.Optional[CellType]` 
    
</dd>
</dl>

<dl>
<dd>

**width:** `typing.Optional[CellWidth]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cells.<a href="src/vergefold/cells/client.py">lock</a>(...) -> CellResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Takes the cell's edit lock for 30 seconds, or renews it if you hold it. While you hold it, nobody else can save or delete the cell. Renew it every 10 seconds while you edit, and release it when you stop; a lock nobody renews lapses on its own. A new cell is already locked by whoever created it. You need to be able to edit the notebook.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.cells.lock(
    notebook_id="notebook_id",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notebook_id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Cell id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cells.<a href="src/vergefold/cells/client.py">unlock</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Releases your edit lock on the cell, so others can edit it. Releasing a lock you do not hold changes nothing and still answers 204.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.cells.unlock(
    notebook_id="notebook_id",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notebook_id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Cell id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.cells.<a href="src/vergefold/cells/client.py">move</a>(...) -> NotebookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Puts a cell in front of the cell `before` names (the first cell puts it at the top), or last when `before` is absent or `null`, and returns the notebook with its new order. You need to be able to edit the notebook. The move is applied to the order as it is when it lands, so two people moving cells at once both keep their moves. A cell someone is editing can be moved. Moving a cell in front of itself changes nothing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.cells.move(
    notebook_id="notebook_id",
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**notebook_id:** `str` — Notebook id
    
</dd>
</dl>

<dl>
<dd>

**id:** `str` — Cell id
    
</dd>
</dl>

<dl>
<dd>

**before:** `typing.Optional[str]` — The cell to put this one in front of; the first cell puts it at the top. Absent or `null` puts it last. A cell that is not in the notebook is a 400.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## agents
<details><summary><code>client.agents.<a href="src/vergefold/agents/client.py">oauth_authorize</a>(...) -> AuthorizeResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Approves a sign-in an agent started, and returns a one-time code. The agent redeems the code at `POST /oauth/token` within 5 minutes, with the verifier only it holds, for an access token and a refresh token. The agent acts with at most the role you choose, Editor by default, and never more than your own roles allow at each request. Approving an agent for the first time, approving a higher role than before, and approving Admin need the same identity check as breaking glass. Approving Admin also alerts the workspace's admins. Each agent has at most 5 sign-ins; a sixth replaces the oldest. A sign-in ends after 24 hours (one hour for Admin), when removed, or when you go.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.agents.oauth_authorize(
    client_id="client_id",
    code_challenge="code_challenge",
    code_challenge_method="code_challenge_method",
    redirect_uri="redirect_uri",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**client_id:** `str` — Which agent is signing in: the address of its client document. `vf` sends the one this API publishes at `oauth/clients/vf.json`. Any other address is fetched, and must be `https` with a path, at most 512 characters.
    
</dd>
</dl>

<dl>
<dd>

**code_challenge:** `str` — The PKCE challenge `vf` sent: base64url SHA-256 of its verifier.
    
</dd>
</dl>

<dl>
<dd>

**code_challenge_method:** `str` — Must be `S256`.
    
</dd>
</dl>

<dl>
<dd>

**redirect_uri:** `str` — Where the code goes. It must be one the client's document lists: an `https` address exactly, or a loopback address on any port. For `vf` that is `http://127.0.0.1:<port>/callback`, or `urn:ietf:wg:oauth:2.0:oob` to show the code for pasting. At most 2048 characters.
    
</dd>
</dl>

<dl>
<dd>

**device_name:** `typing.Optional[str]` — The device the agent runs on, if it says: up to 64 characters. It names the sign-in.
    
</dd>
</dl>

<dl>
<dd>

**resource:** `typing.Optional[str]` — What the sign-in's tokens are for: this API's base address, or that address followed by `/mcp` for the MCP server. Leave it out for the API. A token for one is refused by the other.
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — The role the agent acts with at most: `viewer`, `analyst`, `editor`, `admin` or a custom role's id (`role-…`), never holding a scope you do not. Left out: what you approved for this agent before (never `admin`), else `editor`, and never more than your own role now. `admin` lets it manage people and groups, needs the identity check every time, alerts your workspace's admins, and its sign-in lasts one hour. Whatever scopes the agent asked for, it gets this role's.
    
</dd>
</dl>

<dl>
<dd>

**step_up:** `typing.Optional[BreakGlassStepUp]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/vergefold/agents/client.py">oauth_client_lookup</a>(...) -> ClientLookupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns what an agent says about itself in its client document, and the scopes you approved for it before, if any. The sign-in page shows this before you approve.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.agents.oauth_client_lookup(
    client_id="client_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**client_id:** `str` — The address of the agent's client document, as its sign-in link gives it. At most 512 characters.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/vergefold/agents/client.py">list</a>(...) -> PageAgentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the agents you have approved, each with its scopes and its sign-ins.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.agents.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/vergefold/agents/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes an agent you approved and ends every sign-in it has. Its tokens stop working at their next request. Approving the agent again needs the identity check.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.agents.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Agent id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/vergefold/agents/client.py">client_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ends one sign-in, for example on a device you no longer use. The agent stays connected and its other sign-ins keep working.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.agents.client_delete(
    id="id",
    client_id="client_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Agent id
    
</dd>
</dl>

<dl>
<dd>

**client_id:** `str` — Client id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/vergefold/agents/client.py">user_agent_list</a>(...) -> PageAgentResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

For workspace owners and admins: the agents one person has approved, and each one's sign-ins.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.agents.user_agent_list(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.agents.<a href="src/vergefold/agents/client.py">user_agent_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

For workspace owners and admins: removes one of a person's agents and ends its sign-ins.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.agents.user_agent_delete(
    id="id",
    agent_id="agent_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**agent_id:** `str` — Agent id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## playbooks
<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">list_waiting_runs</a>(...) -> PlaybookRunListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the runs stopped at a `contain` step, the soonest to lapse first, a page at a time: only those you may decide (`POST /playbooks/{id}/runs/{run_id}/decisions`), each with the `frozen_args` and `args_sha256` of its waiting step. A page may hold fewer than `limit` with a `next_cursor`: runs you may not decide are left out. Follow `next_cursor` until it is null.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.list_waiting_runs(
    status="waiting",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**status:** `RunListStatus` — Must be `waiting`
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's next_cursor
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">list</a>(...) -> PagePlaybookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the playbooks you may read, a page at a time. Follow `next_cursor` until it is null. A row carries no `source`; `GET /playbooks/{id}` has it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">create</a>(...) -> PlaybookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a playbook as its version 1. A `key` another playbook of the workspace uses is refused with 409. `data_group_id` names the group whose reach decides which rows its runs read; only a member of that group may name it (403).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.create(
    key="key",
    name="name",
    source="source",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CreatePlaybookRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">apply</a>(...) -> PlaybookPlanResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes the playbooks in the `managed_by` scope match the body: creates, updates and deletes playbooks by key. Safe to repeat; the response lists what changed. A managed playbook can then be edited, restored or deleted only by another apply for its scope. An apply never widens a playbook: a version asking for scopes beyond what was approved is saved and listed in `approval_pending`, and waits for someone to approve it in the app. At most 100 playbooks per request, and you need permission to write each playbook it touches.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, CreatePlaybookRequest

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.apply(
    managed_by="managed_by",
    playbooks=[
        CreatePlaybookRequest(
            key="key",
            name="name",
            source="source",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `PlaybookSetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">plan</a>(...) -> PlaybookPlanResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows what applying this set of playbooks would create, update and delete, without changing anything, and which would wait for someone to approve the scopes they declare. Every file the apply would save is validated as a save validates it. Playbooks are matched by key within the `managed_by` scope. At most 100 playbooks per request. A client needs only the `playbooks:read` scope; the plan is refused if it may not make one of the changes.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, CreatePlaybookRequest

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.plan(
    managed_by="managed_by",
    playbooks=[
        CreatePlaybookRequest(
            key="key",
            name="name",
            source="source",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `PlaybookSetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">get</a>(...) -> PlaybookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one playbook with its file. A playbook you cannot read answers 404, as every route under `/playbooks/{id}` does.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the playbook and all its saved versions. A 409 means it was saved while being deleted; send the delete again.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">patch</a>(...) -> PlaybookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes the fields you send and saves them as a new version. A playbook that names a data group is changed only by a member of that group (403); anyone who may edit it may clear the group alone (`data_group_id: null`).
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.patch(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**data_group_id:** `typing.Optional[str]` — The playbook's data group. Absent leaves it; `null` clears it. Only a member of the group may name it, or change a playbook that names it; anyone who may edit the playbook may clear it, with no other change.
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**source:** `typing.Optional[str]` — The playbook file. Not empty, and at most 65,536 bytes.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this playbook in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the playbook may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The playbook's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">approve</a>(...) -> PlaybookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes the newest version the one that runs, with the scopes its file declares. A version that asks for no scope beyond what was approved runs as soon as it is saved; one that asks for more waits for this, and the approved version keeps running meanwhile. Only a person approves, never a token, an app or an agent: someone who may edit the playbook and holds every scope it declares. Send the version you reviewed: any other answers 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.approve(
    id="id",
    version=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**version:** `int` — The version you reviewed: the playbook's newest. Any other is a 409, so you approve exactly the file you read.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">mute</a>(...) -> PlaybookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts no new run of the playbook until the time you give, at most 7 days ahead. Needs the permission an edit needs, and saves no version.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.mute(
    id="id",
    until="until",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**until:** `str` — When the mute ends: an RFC 3339 instant in the future, at most seven days away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">unmute</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ends a playbook's mute now. Unmuting one that is not muted succeeds and changes nothing. Answers 204 with no body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.unmute(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">list_runs</a>(...) -> PlaybookRunListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the playbook's runs, newest first, a page at a time, each with its steps. Runs are kept 90 days. Anyone who may read the playbook reads its runs. Follow `next_cursor` until it is null.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.list_runs(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's next_cursor
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">start_run</a>(...) -> PlaybookRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Starts a run of the playbook's approved version, on the alert or incident you name, or on neither. The approved version must name `manual` under `on:`, and the playbook must be enabled and not muted. You need `playbooks:run`, which agents never hold: the run acts with the playbook's approved permissions, not yours. You and the playbook must both be able to read the alert or incident. Read the run back to follow its steps.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.start_run(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**alert_id:** `typing.Optional[str]` — The alert to run on. You and the playbook must both be able to read it.
    
</dd>
</dl>

<dl>
<dd>

**dry_run:** `typing.Optional[bool]` — Run the newest version without changing anything: `run_query` steps run, every other step records what it would do. Needs `playbooks:write`, not `playbooks:run`.
    
</dd>
</dl>

<dl>
<dd>

**incident_id:** `typing.Optional[str]` — The incident to run on. You and the playbook must both be able to read it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">get_run</a>(...) -> PlaybookRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one run: the version it ran, what started it, its status, and each step's status, arguments, output summary and error.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.get_run(
    id="id",
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — Run id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">decide_step</a>(...) -> PlaybookRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

A `contain` step waits for a person before it acts. Send the `args_sha256` you were shown (`GET /playbook-runs?status=waiting` or the run), the `step_ref` if the step has one, and `approved` or `declined`. Only a person signed in decides, never a token, an app or an agent: someone who holds `playbooks:run` and may read the alert or incident the run serves. An approved step starts again at once, and fails, never waiting a second time, if its arguments, the playbook's approval or the integration's grant no longer match. Sending the decision already made answers 200 and changes nothing; the other one answers 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.decide_step(
    id="id",
    run_id="run_id",
    args_sha256="args_sha256",
    decision="approved",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — Run id
    
</dd>
</dl>

<dl>
<dd>

**args_sha256:** `str` — The step's `args_sha256`, as shown.
    
</dd>
</dl>

<dl>
<dd>

**decision:** `StepDecision` 
    
</dd>
</dl>

<dl>
<dd>

**step_ref:** `typing.Optional[str]` — The waiting step's `ref`; `null` for a step without one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">undo_step</a>(...) -> PlaybookRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Asks to undo a `contain` step that succeeded. The answer is a new run of one step, the reverse action, which waits for a person's approval like any `contain` step: asking undoes nothing. Name the step by its `step_ref` (`null` for a step without one). Only a person signed in, never a token, an app or an agent, who holds `playbooks:run` and may read the alert or incident the run serves. A step is asked to be undone once, even if that undo is declined, expires or fails. A playbook that is disabled or muted can still be undone, while its approval covers the reverse.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.undo_step(
    id="id",
    run_id="run_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**run_id:** `str` — Run id
    
</dd>
</dl>

<dl>
<dd>

**step_ref:** `typing.Optional[str]` — The step's `ref`; `null` for a step without one.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">list_versions</a>(...) -> PlaybookVersionListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Every save of a playbook is a version. Returns them newest first, a page at a time, each with who saved it and when.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.list_versions(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's next_cursor
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">get_version</a>(...) -> PlaybookVersionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the whole playbook as that version saved it, with who saved it and when.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.get_version(
    id="id",
    version="version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — Version number, from 1
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.playbooks.<a href="src/vergefold/playbooks/client.py">restore_version</a>(...) -> PlaybookResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves a new version equal to version `{version}`. Needs the permission an edit needs. A version the playbook already equals writes nothing and answers the playbook as it is.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.playbooks.restore_version(
    id="id",
    version="version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Playbook id
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — Version number, from 1
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Queries
<details><summary><code>client.queries.<a href="src/vergefold/queries/client.py">list</a>(...) -> QueryListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The query runs you may open, newest first, a page at a time: those you could run now. Follow `next_cursor` until it is null: a page may be short, or even empty, while more remain. Under break-glass you see every run.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.queries.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**source:** `typing.Optional[QuerySource]` — Filter by source
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[QueryState]` — Filter by state
    
</dd>
</dl>

<dl>
<dd>

**cell_id:** `typing.Optional[str]` — Filter by cell id
    
</dd>
</dl>

<dl>
<dd>

**notebook_id:** `typing.Optional[str]` — Filter by notebook id. With cell_id, the run that cell shows opens through the notebook
    
</dd>
</dl>

<dl>
<dd>

**rule_id:** `typing.Optional[str]` — Filter by rule id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.queries.<a href="src/vergefold/queries/client.py">create</a>(...) -> QueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Submits VFQL to run and returns the new query run. The body is the same one compile takes, so text that compiles is text that runs. Text that does not compile is refused with a 400 carrying the same diagnostics. The run's result is kept for your workspace, and opens for whoever could run it now.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, QueryText

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.queries.create(
    query=QueryText(
        text="text",
        vfql_version="vfql_version",
    ),
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**query:** `QueryText` — The VFQL to run, its grammar version, and its parameter values — **the same [`QueryText`] `POST /queries/compile` takes**.
    
</dd>
</dl>

<dl>
<dd>

**cell:** `typing.Optional[QueryCellRef]` 
    
</dd>
</dl>

<dl>
<dd>

**priority:** `typing.Optional[int]` — Higher values run first among your own queued runs. Defaults to 0; from -100 to 100.
    
</dd>
</dl>

<dl>
<dd>

**sample_rows:** `typing.Optional[typing.Dict[str, typing.Optional[typing.List[typing.Dict[str, typing.Any]]]]]` — Sample rows to run the query over, by table name, in place of what the tables hold. Each row is an object from column name to value. With it the query reads no stored data: a table that is not named is empty, and a column a row leaves out is null. The query compiles as a scheduled rule's does, and `time_range` is ignored. At most 8 tables, 25 rows a table and 32 KB of rows. It is how a rule is tested.
    
</dd>
</dl>

<dl>
<dd>

**sample_tables:** `typing.Optional[typing.List[SampleTable]]` — Tables a rule set would create, so `sample_rows` can test a rule set before it is applied. Only with `sample_rows`. Each table the query or the rows name that you cannot query reads as if it held the columns its `query` returns, as applying the set would make it. A table you can query keeps its own columns. Each `query` is compiled and never run. One table may read through at most 7 others in this list, a chain of 8.
    
</dd>
</dl>

<dl>
<dd>

**time_range:** `typing.Optional[TimeWindow]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.queries.<a href="src/vergefold/queries/client.py">compile</a>(...) -> CompileQueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Checks VFQL against the tables your groups can query (every table, under break-glass) and returns the SQL or the diagnostics. It runs nothing and uses no credits. Text that does not compile still answers 200, with diagnostics and no SQL; a 400 means the grammar version is unknown.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.queries.compile(
    text="text",
    vfql_version="vfql_version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `QueryText` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.queries.<a href="src/vergefold/queries/client.py">ask_vfql</a>(...) -> QueryDraftResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Writes VFQL that answers your question, over the tables you may query, compiles it and returns it. It never runs it: read the query, then run it yourself. An owner or admin can turn drafts off for the workspace; then this answers 409. The model is sent your question and those tables' names and their columns' names and types, never their rows, and no column that is masked or hidden from you. If any column is, views are sent by name without their columns. It uses credits, and the audit log records your question.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.queries.ask_vfql(
    question="question",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**question:** `str` — What to ask of your data, in plain words.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.queries.<a href="src/vergefold/queries/client.py">get</a>(...) -> QueryResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one query run and where it stands. Poll it until it finishes, then read its results. Name the notebook and VFQL cell you opened it from to open a run that notebook shows.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.queries.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Query id
    
</dd>
</dl>

<dl>
<dd>

**notebook_id:** `typing.Optional[str]` — The notebook you opened the run from. Give it with cell_id
    
</dd>
</dl>

<dl>
<dd>

**cell_id:** `typing.Optional[str]` — The VFQL cell in that notebook that shows the run
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.queries.<a href="src/vergefold/queries/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stops a query that is still running. Only the person who ran it (or an agent acting for them), an admin or the owner can cancel it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.queries.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Query id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.queries.<a href="src/vergefold/queries/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this query in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the query may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.queries.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The query's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.queries.<a href="src/vergefold/queries/client.py">get_results</a>(...) -> QueryResultsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the rows a finished query produced, a page at a time: 50 by default, up to 100. Follow `next_cursor` until it is null. Past the millionth row the cursor is refused; export the results instead. Name the notebook and VFQL cell you opened the run from, as for the run.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.queries.get_results(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Query id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**notebook_id:** `typing.Optional[str]` — The notebook you opened the run from. Give it with cell_id
    
</dd>
</dl>

<dl>
<dd>

**cell_id:** `typing.Optional[str]` — The VFQL cell in that notebook that shows the run
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## roles
<details><summary><code>client.roles.<a href="src/vergefold/roles/client.py">list</a>(...) -> PageRoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the six built-in roles, least first, then the workspace's custom roles, each with the scopes it holds. A person holding a scope beyond a Member's may read them, to pick a role for an app, a client or an agent; a Member, an agent or an app may not.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.roles.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.roles.<a href="src/vergefold/roles/client.py">create</a>(...) -> RoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a custom role: a name and scopes, each one the Editor role holds. A scope Editor does not hold, such as `users:write`, `groups:write`, `domains:read`, `billing:read` or `workspace:read`, is a 400. A person's or a group's `role` may then name the new role's id. Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.roles.create(
    name="name",
    scopes=[
        "scopes"
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**name:** `str` 
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.List[str]` — `<resource>:<action>` scopes, each one Editor holds. Anything else, such as `users:write` or `billing:read`, is a 400.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Markdown.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.roles.<a href="src/vergefold/roles/client.py">get</a>(...) -> RoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one role and its scopes: a built-in role by its name (`member`, `viewer`, `analyst`, `editor`, `admin`, `owner`), or a custom role by its id. A person on the security team may read one (a Member is refused); an agent or an app may not.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.roles.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A built-in role's name or a custom role's id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.roles.<a href="src/vergefold/roles/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes a custom role and takes it off every person and group holding it: a person whose own role it was is left with no role of their own, and a group that granted it grants none. A built-in role cannot be deleted (400). Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.roles.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A custom role's id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.roles.<a href="src/vergefold/roles/client.py">update</a>(...) -> RoleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes a custom role's name, description or scopes; a field left out keeps its value. Every person and group holding the role holds the new scopes from their next request. A built-in role cannot be edited (400), and neither can a scope the Editor role does not hold be added. Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.roles.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — A custom role's id
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Markdown. Absent leaves it as it is; blank (`""`) clears it.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**scopes:** `typing.Optional[typing.List[str]]` — Replaces the role's scopes. Absent leaves them as they are.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## rules
<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">list</a>(...) -> PageRuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the workspace's rules, a page at a time. Every SOC role reads them. Follow `next_cursor` until it is null; a filtered page may be short, even empty, while it is set. A row carries no `query`; `GET /rules/{id}` has it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**q:** `typing.Optional[str]` — A case-insensitive substring of the rule's name
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` — Only the enabled rules (`true`) or the disabled ones (`false`)
    
</dd>
</dl>

<dl>
<dd>

**failed:** `typing.Optional[bool]` — Only the rules whose last run failed (`true`), or those whose last run did not (`false`)
    
</dd>
</dl>

<dl>
<dd>

**query_contains:** `typing.Optional[str]` — Only the rules whose query text holds this text, case-sensitive, comments and strings included. A row still carries no query: `GET /rules/{id}` has it
    
</dd>
</dl>

<dl>
<dd>

**tag:** `typing.Optional[typing.Union[str, typing.Sequence[str]]]` — Only rules with every tag given: `key` matches any value of that key, `key:value` matches exactly. Repeat it for more. At most 20
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">create</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a scheduled rule in the workspace. You need permission to write rules. A `key` that another rule already uses is refused with 409; use create-or-replace by key to change that rule.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.create(
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `CreateRuleRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">apply</a>(...) -> RulePlanResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes the rules in the `managed_by` scope match the body: creates, updates and deletes rules by key. Safe to repeat; the response lists what changed. At most 500 rules per request, and you need permission to write each rule it touches. Each table named in `fills` that does not exist is created, filled by its rule, and one a deleted rule left is linked to its new rule; both need permission to write tables. A table a kept rule fills while no `fills` entry names the rule is unlinked from it, before any rule is written: it keeps its rows, and the rule stops writing to it. A table is never deleted.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, CreateRuleRequest

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.apply(
    managed_by="managed_by",
    rules=[
        CreateRuleRequest(
            name="name",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `RuleSetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">upsert_by_key</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates the rule with this key in the workspace, or replaces that rule's definition with the body. Sending the same body again changes nothing. Answers 201 when it created the rule and 200 otherwise.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.upsert_by_key(
    key_="key",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**key:** `str` — Rule key
    
</dd>
</dl>

<dl>
<dd>

**request:** `CreateRuleRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">plan</a>(...) -> RulePlanResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Shows what applying this set of rules would create, update and delete, without changing anything. Rules are matched by key within the `managed_by` scope; a key names one rule in the workspace. At most 500 rules per request. A client needs only the `rules:read` scope; the plan is refused if its app may not make one of the changes. `create_tables` lists the tables named in `fills` that the apply would create, `relink_tables` those a deleted rule left that it would link to their new rule, and `unlink_tables` those a rule the set keeps without a `fills` entry fills, which it would unlink, keeping their rows.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, CreateRuleRequest

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.plan(
    managed_by="managed_by",
    rules=[
        CreateRuleRequest(
            name="name",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `RuleSetRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">get</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one rule. You need permission to read rules. A rule you cannot read answers 404, as every route under `/rules/{id}` does.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the rule and all its saved versions. You need permission to write the rule. A 409 means it was saved while being deleted; send the delete again.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">patch</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes only the fields in the body and saves the result as the rule's next version. You need permission to write the rule. A rule managed as code changes only through an apply. A 409 means the rule changed while you saved; nothing was written, so retry.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.patch(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**alerting:** `typing.Optional[RuleAlerting]` 
    
</dd>
</dl>

<dl>
<dd>

**backfill_days:** `typing.Optional[int]` — Absent leaves it as it is; `null` removes it. A rule backfills once, so setting it after that writes nothing.
    
</dd>
</dl>

<dl>
<dd>

**data_group_id:** `typing.Optional[str]` — The rule's data group. Absent leaves it; `null` clears it. Only a member of the group may name it, or change a rule that names it; anyone who may edit the rule may clear it, with no other change.
    
</dd>
</dl>

<dl>
<dd>

**description:** `typing.Optional[str]` — Markdown. Absent leaves it as it is; blank (`""`) clears it.
    
</dd>
</dl>

<dl>
<dd>

**enabled:** `typing.Optional[bool]` 
    
</dd>
</dl>

<dl>
<dd>

**lookback_days:** `typing.Optional[int]` — Absent leaves it as it is; `null` returns it to 1 day.
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**query:** `typing.Optional[QueryText]` 
    
</dd>
</dl>

<dl>
<dd>

**schedule:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**tags:** `typing.Optional[Tags]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this rule in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the rule may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The rule's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">approve</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lets one version of a rule that reads the Vergefold source's rows of the event tables (`vf_auth`, `vf_activity`, `vf_data_access`) run. You must be an admin, signed in to the app, in a break-glass session. Name the rule's current `version`, and in `table_id` the table it fills, if any: any later change to the rule ends the approval, and its runs write into no other table.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.approve(
    id="id",
    version=1,
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**version:** `int` — The rule version you reviewed: the rule's `version` now. Refused once the rule has moved past it.
    
</dd>
</dl>

<dl>
<dd>

**table_id:** `typing.Optional[str]` — The id of the table the rule fills (`derived_table.table_id` on the rule), left out when it fills none. Refused when the rule fills another.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">revoke_approval</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a rule's approval to read the audit log, so its next run is refused. You must be an admin; no break-glass is needed. Revoking from a rule with no approval succeeds and changes nothing. Answers 204 with no body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.revoke_approval(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">create_backtest</a>(...) -> RuleRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Runs the rule over a past time window. It raises no alerts and does not change the rule. Follow it in the rule's runs and read its matches from the query results. A rule has at most one run pending or in progress.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.create_backtest(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**from:** `typing.Optional[str]` — Read what arrived after this instant (RFC 3339), at most 365 days ago. Leave it out to read everything kept.
    
</dd>
</dl>

<dl>
<dd>

**to:** `typing.Optional[str]` — Up to this instant (RFC 3339), not in the future; now when absent. Only with `from`.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">duplicate</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a new rule with the same definition. You need to read the original and to write rules. The copy starts its own version history.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.duplicate(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">mute</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Stops a rule raising alerts until the time you give, at most 7 days ahead. The rule keeps running and recording what it finds. You need the permission an edit needs.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.mute(
    id="id",
    until="until",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**until:** `str` — When the mute ends: an RFC 3339 instant in the future, at most seven days away.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">unmute</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ends a rule's mute now, so it raises alerts again. Unmuting a rule that is not muted succeeds and changes nothing. Answers 204 with no body.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.unmute(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">get_reads</a>(...) -> RuleReadsResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Each name is resolved as the rule resolves it when it runs. A table is linked (`table`) only when you may open it; a table you may not, a name that matches no table and one that matches several all read as the name alone.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.get_reads(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">list_runs</a>(...) -> RuleRunListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Pages hold `limit` runs, 50 when absent. Follow `next_cursor` until it is null. With `totals=true` the response also counts every kept run of the rule (about six months): total, succeeded and failed.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.list_runs(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's next_cursor
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**totals:** `typing.Optional[bool]` — true to also count every kept run of the rule: total, succeeded and failed
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">create_run</a>(...) -> RuleRunResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Queues a run of the rule, which starts shortly. A rule has at most one run pending or in progress; asking for another answers 409.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.create_run(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">tuning_application_create</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves the draft's query as the rule's next version, through the same checks an edit passes, then removes the draft. Only a person with permission to write the rule can apply it; an app or an agent cannot. A rule managed as code answers 409, and so does a rule whose query changed since the draft was made. To discard the draft instead, delete it: the rule then gets no new draft for 14 days.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.tuning_application_create(
    id="id",
    draft_rule_id="draft_rule_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**draft_rule_id:** `str` — The draft rule, as `GET /rules/{id}/tuning-draft` names it.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">tuning_draft_get</a>(...) -> RuleTuningDraftAnswer</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Answers the newest draft of this rule that is still waiting for a person, with the verdicts it came from and how a backtest of it compares with them: which alerts it would stop raising, which true positives it keeps and which it would hide. `draft` is `null` when none waits. `applies` is false once the rule's query changed since the draft was made.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.tuning_draft_get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">verdict_rates</a>(...) -> VerdictRatesResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

The rule's alerts opened in the last `days` days that you may see, and how many of them carry each verdict now. An alert with no verdict counts in `alerts` alone.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.verdict_rates(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**days:** `typing.Optional[int]` — How many days back, ending now: a whole number from 1 to 90; 90 when absent
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">list_versions</a>(...) -> RuleVersionListResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Newest first, `limit` a page (50 when absent); follow `next_cursor` until it is null. Who saved each version is a person, by user id and current name, or an app installation.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.list_versions(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's next_cursor
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">get_version</a>(...) -> RuleVersionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the whole rule definition as that version saved it, with who saved it and when.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.get_version(
    id="id",
    version="version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — Version number, from 1
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.rules.<a href="src/vergefold/rules/client.py">restore_version</a>(...) -> RuleResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Saves a new version equal to version `{version}`. Needs the permission an edit needs and passes the same checks. A rule managed as code answers 409. A version the rule already equals writes nothing and answers the rule as it is.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.rules.restore_version(
    id="id",
    version="version",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Rule id
    
</dd>
</dl>

<dl>
<dd>

**version:** `str` — Version number, from 1
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## scim
<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">group_list</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the groups the calling identity provider provisioned. Filters support `eq` on `displayName` and `externalId`. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.group_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[str]` — SCIM filter (displayName eq / externalId eq)
    
</dd>
</dl>

<dl>
<dd>

**start_index:** `typing.Optional[int]` — Position of the first result, starting at 1
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — Page size
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">group_create</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a Vergefold group from a SCIM group, owned by the calling identity provider. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.group_create(
    display_name="displayName",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ScimGroupBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">group_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one group the calling identity provider provisioned. A group it did not provision is 404. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.group_get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Vergefold group id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">group_replace</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the group's name, `externalId` and whole membership with the body's (RFC 7644 §3.5.1). No `members` leaves the group with none. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.group_replace(
    id="id",
    display_name="displayName",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Vergefold group id
    
</dd>
</dl>

<dl>
<dd>

**request:** `ScimGroupBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">group_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deletes the group, removes it from every member and revokes its grants. Members keep their other groups. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.group_delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Vergefold group id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">group_patch</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Renames the group, changes its `externalId`, or replaces, adds or removes its members, with or without a `path`. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, ScimGroupPatchOperation

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.group_patch(
    id="id",
    operations=[
        ScimGroupPatchOperation(
            op="op",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Vergefold group id
    
</dd>
</dl>

<dl>
<dd>

**operations:** `typing.List[ScimGroupPatchOperation]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">resource_types</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the SCIM resource types this server serves: users and groups. No sign-in is required.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.resource_types()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">schemas</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the SCIM schemas this server supports. No sign-in is required.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.schemas()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">service_provider_config</a>() -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Describes the SCIM features this server supports, such as filtering and PATCH, and how to authenticate. No sign-in is required.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.service_provider_config()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">user_list</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Lists the users the calling identity provider provisioned. Filters support `eq` on `userName`, `externalId` and the work email. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.user_list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**filter:** `typing.Optional[str]` — SCIM filter (userName eq / externalId eq / emails[type eq "work"].value eq)
    
</dd>
</dl>

<dl>
<dd>

**start_index:** `typing.Optional[int]` — Position of the first result, starting at 1
    
</dd>
</dl>

<dl>
<dd>

**count:** `typing.Optional[int]` — Page size
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">user_create</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a user owned by the calling identity provider. The user's email domain must be one of that identity provider's domains. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.user_create()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ScimUserBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">user_get</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one user the calling identity provider provisioned. A user it did not provision is 404. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.user_get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Vergefold user id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">user_replace</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the user's email, name and `active` with the body's (RFC 7644 §3.5.1). A name the body leaves out is cleared; an `active` it leaves out is kept. The same rules as an update apply. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.user_replace(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Vergefold user id
    
</dd>
</dl>

<dl>
<dd>

**request:** `ScimUserBody` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">user_delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Deactivates the user and ends their sessions. The user record is kept for audit, not deleted. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.user_delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Vergefold user id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.scim.<a href="src/vergefold/scim/client.py">user_patch</a>(...) -> typing.Any</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes `active`, `displayName`, `name`, `userName` or `emails`, with or without a `path`. Attributes Vergefold does not store, such as `externalId`, `title`, `phoneNumbers`, `addresses` and extension schemas, are accepted and ignored. A new email must be on one of the identity provider's domains and not another user's, and an administrator's email does not change over SCIM. Setting `active` to false deactivates the user and ends their sessions. Your identity provider calls this with its SCIM bearer token.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold, ScimUserPatchOperation

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.scim.user_patch(
    id="id",
    operations=[
        ScimUserPatchOperation(
            op="op",
        )
    ],
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Vergefold user id
    
</dd>
</dl>

<dl>
<dd>

**operations:** `typing.List[ScimUserPatchOperation]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## services
<details><summary><code>client.services.<a href="src/vergefold/services/client.py">list</a>(...) -> PageServiceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the workspace's services: each a name, the one group that maintains it and the selectors that say which assets are its. Every role but Member reads them all. A Member reads only the services in their slices, as the exposures' (a service an asset they may read is homed in), each with its id, name, maintaining group and the person id of that group's lead, and no selectors.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.services.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.services.<a href="src/vergefold/services/client.py">create</a>(...) -> ServiceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Creates a service: a name, the group that maintains it and, optionally, its selectors. Editors and admins may call this. A name is unique in the workspace, compared trimmed and in lower case.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.services.create(
    group_id="group_id",
    name="name",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**group_id:** `str` — The group that maintains the service.
    
</dd>
</dl>

<dl>
<dd>

**name:** `str` — Unique in the workspace, compared trimmed and in lower case.
    
</dd>
</dl>

<dl>
<dd>

**selectors:** `typing.Optional[Selectors]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.services.<a href="src/vergefold/services/client.py">get</a>(...) -> ServiceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one service.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.services.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Service id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.services.<a href="src/vergefold/services/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a service and frees its name.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.services.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Service id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.services.<a href="src/vergefold/services/client.py">update</a>(...) -> ServiceResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes a service's `name`, hands it to another group with `group_id`, or replaces its whole set of `selectors`. A field left out keeps its value.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.services.update(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Service id
    
</dd>
</dl>

<dl>
<dd>

**group_id:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**selectors:** `typing.Optional[Selectors]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## StorageKey
<details><summary><code>client.storage_key.<a href="src/vergefold/storage_key/client.py">get</a>() -> StorageKeyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the KMS key in your AWS account that encrypts your workspace's data. If none is set, the call answers 404 and your data is encrypted with a key Vergefold manages for your workspace. Only admins may call this.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.storage_key.get()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.storage_key.<a href="src/vergefold/storage_key/client.py">set</a>(...) -> StorageKeyResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Sets or replaces the KMS key in your AWS account that encrypts your workspace's data. Only the workspace owner may call this. The key must be one Vergefold can use, as set up by the storage key setup templates.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.storage_key.set(
    integration_id="integration_id",
    key_arn="key_arn",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**integration_id:** `str` — The `aws` integration whose account holds the key. Any in the workspace: the storage key is the owner's. The key ARN's account must be the integration's, or the PUT is refused before anything is written.
    
</dd>
</dl>

<dl>
<dd>

**key_arn:** `str` — AWS KMS key ARN the workspace's data is encrypted under, in the workspace's own region (`GET /storage-key/iam-template`'s `region`).
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.storage_key.<a href="src/vergefold/storage_key/client.py">clear</a>()</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes your storage key. Your data is then encrypted with a key Vergefold manages for your workspace. Only the workspace owner may call this.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.storage_key.clear()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.storage_key.<a href="src/vergefold/storage_key/client.py">iam_template_get</a>(...) -> StorageKeyIamTemplateResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns what to deploy in your AWS account so that Vergefold can use your KMS key: an IAM role template, the key policy statement in two forms, and the identity provider snippet, filled in for the account you name. Only admins may call this. It changes nothing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.storage_key.iam_template_get(
    account_id="account_id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**account_id:** `str` — The customer's 12-digit AWS account id to render the artifacts for
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## Users
<details><summary><code>client.users.<a href="src/vergefold/users/client.py">list</a>(...) -> PageUserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns every user in the workspace in one page. Admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">create</a>(...) -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Adds a user ahead of their first sign-in through your identity provider. Admins and the owner only; only the owner may make the new user an admin. Any groups you name must already exist, and `provisioned_by` must be one of your identity providers whose domains include the user's email domain.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.create(
    email="email",
    provisioned_by="provisioned_by",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**email:** `str` — One address: a single `@`, a non-empty local part and a domain with a dot. An address another user already has is a 409.
    
</dd>
</dl>

<dl>
<dd>

**provisioned_by:** `str` — The identity provider this user signs in through. Required: a user who signs in with a password is invited instead (`POST /invitations`), because only redeeming an invitation creates their account. The id of one of this workspace's identity providers, whose domains include the email's domain; anything else is a 400.
    
</dd>
</dl>

<dl>
<dd>

**avatar:** `typing.Optional[str]` — An `https://` URL.
    
</dd>
</dl>

<dl>
<dd>

**group_ids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` 
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — `viewer`, `analyst` or `editor`; `admin` only by the owner. Never `owner`.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[UserStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">get_self</a>() -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the signed-in user, including the groups they are on. You act as every one of them at once.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.get_self()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">get</a>(...) -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns one user. Anyone but a Member may read their own user (a Member reads it at `/users/me`); admins and the owner may read any user.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.get(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes a user from the workspace and ends their sessions. Admins and the owner only. You cannot remove yourself, and nobody can remove the owner: transfer ownership first.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">patch</a>(...) -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes only the fields you send. You may change your own name and avatar; a Member is refused here. Email, groups and status need an admin, and only the owner may change who is an admin; an admin may only change the name, email, groups or status of users below their own role. The name of a user your identity provider manages is changed there.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.patch(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**avatar:** `typing.Optional[str]` — An `https://` URL.
    
</dd>
</dl>

<dl>
<dd>

**email:** `typing.Optional[str]` — For a person who signs in with a password, the change waits for the new address to confirm it: the response carries it as `pending_email`, and mail about the account keeps going to the old address until then. For a person who signs in through an identity provider, it changes at once.
    
</dd>
</dl>

<dl>
<dd>

**group_ids:** `typing.Optional[typing.List[str]]` 
    
</dd>
</dl>

<dl>
<dd>

**name:** `typing.Optional[str]` — Yours, or, for an admin, the name of someone below their role; the owner renames anyone. A person whose identity provider manages them is renamed there: a new name here is a `409`. Their current name counts as no change, so a client may resend it.
    
</dd>
</dl>

<dl>
<dd>

**role:** `typing.Optional[str]` — Typed, so a role nobody names is a 400 naming the field. An admin sets `viewer`, `analyst` or `editor` on someone below them, never on themselves; setting `admin`, or changing an admin's role, is the owner's. `owner` is never set here: ownership moves only by transfer. The user's current role counts as no change, so a client may resend it. A custom role's id (`role-…`) sets that role, an admin's to set as the roles below Admin are. A person acts with the union of this role and their groups' roles.
    
</dd>
</dl>

<dl>
<dd>

**status:** `typing.Optional[UserStatus]` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">activity</a>(...) -> ActivityResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Changes to this user in the past 90 days, newest first, a page at a time, from the audit log. Anyone who can read the user may call this; only owners and admins see IP addresses and the full-history query. A new change can take a few seconds to appear.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.activity(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — The user's id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">cancel_email_change</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Withdraws an email address change that the new address has not confirmed yet. The link sent to it stops working. Who may change the person's email may cancel it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.cancel_email_change(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">account_admin_reset_mfa</a>(...) -> AdminMfaResetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Clears the user's authenticator app, passkeys and security keys as sign-in factors, and emails them a link to set up a new one. Their next password sign-in asks them to set one up. Use it when someone has lost their second factor. Workspace owners and admins only; a user who signs in through an identity provider (SSO) is refused with 400.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.account_admin_reset_mfa(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Target user id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">transfer_ownership</a>(...) -> UserResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Makes this user the workspace's owner, and you become an admin. Owner only, and the new owner must already be an admin. Both of you are signed out so the change takes effect.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.transfer_ownership(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">account_admin_reset_password</a>(...) -> AdminPasswordResetResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Replaces the user's current password so it no longer works, and emails them a link to set a new one. Workspace owners and admins only. A user who signs in through an identity provider (SSO) is refused with 400.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.account_admin_reset_password(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Target user id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">revoke_sessions</a>(...) -> SessionRevocationResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Ends every session this user holds, within 30 seconds, and signs their agents out: each agent stays approved and must sign in again. Their password and second factors do not change. Admins only, and only the owner may sign the owner out.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.revoke_sessions(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.users.<a href="src/vergefold/users/client.py">list_sessions</a>(...) -> PageUserSessionResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the sessions this user can still use, a page at a time, in no particular order. Follow `next_cursor` until it is null; a page may be short while it is set. The user themselves, admins and the owner only.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.users.list_sessions(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — User id
    
</dd>
</dl>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

## ChatLinks
<details><summary><code>client.chat_links.<a href="src/vergefold/chat_links/client.py">lookup</a>(...) -> ChatLinkLookupResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the Slack or Teams account a link from Slack or Teams would link to you, so you can check it before you confirm. Looking it up changes nothing.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.chat_links.lookup(
    token="token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ChatLinkTokenRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.chat_links.<a href="src/vergefold/chat_links/client.py">list</a>(...) -> PageChatLinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Returns the Slack and Teams accounts linked to you that still act as you.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.chat_links.list()

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**cursor:** `typing.Optional[str]` — The previous page's `next_cursor`. Absent for the first page.
    
</dd>
</dl>

<dl>
<dd>

**limit:** `typing.Optional[int]` — Rows per page, from 1 to 100. 50 when absent.
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.chat_links.<a href="src/vergefold/chat_links/client.py">create</a>(...) -> ChatLinkResponse</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Links the Slack or Teams account a link from Slack or Teams names to you, so its clicks on alert buttons act as you, with your access, until the link expires after the workspace's maximum session length. The link works once. Confirm it from your own sign-in, in the browser or the app. Linking the same account again renews it.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.chat_links.create(
    token="token",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**request:** `ChatLinkTokenRequest` 
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

<details><summary><code>client.chat_links.<a href="src/vergefold/chat_links/client.py">delete</a>(...)</code></summary>
<dl>
<dd>

#### 📝 Description

<dl>
<dd>

<dl>
<dd>

Removes one of your linked accounts. Its clicks act as no one from then on.
</dd>
</dl>
</dd>
</dl>

#### 🔌 Usage

<dl>
<dd>

<dl>
<dd>

```python
from vergefold import Vergefold

client = Vergefold(
    client_id="<clientId>",
    client_secret="<clientSecret>",
    base_url="https://yourhost.com/path/to/api",
)

client.chat_links.delete(
    id="id",
)

```
</dd>
</dl>
</dd>
</dl>

#### ⚙️ Parameters

<dl>
<dd>

<dl>
<dd>

**id:** `str` — Chat link id
    
</dd>
</dl>

<dl>
<dd>

**request_options:** `typing.Optional[RequestOptions]` — Request-specific configuration.
    
</dd>
</dl>
</dd>
</dl>


</dd>
</dl>
</details>

