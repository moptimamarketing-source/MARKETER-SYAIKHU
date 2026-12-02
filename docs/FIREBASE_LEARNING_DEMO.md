# [Belajar] Borang Firebase — berasingan dari borang utama

Ini adalah **borang kedua**, khusus untuk belajar Firebase/Firestore.
Borang utama (`/`, guna Supabase) tidak disentuh — dua-dua wujud serentak
dalam project yang sama.

| | Borang utama | Borang belajar Firebase |
|---|---|---|
| URL | `/` | `/firebase-demo` |
| API route | `src/app/api/register/route.ts` | `src/app/api/register-firebase/route.ts` |
| Database | Supabase (Postgres/SQL) | Firestore (NoSQL) |
| Meta/Google tracking | Ya | Tidak (sengaja dibuang untuk fokus belajar DB je) |

## Setup Firebase

1. Buat project percuma di [console.firebase.google.com](https://console.firebase.google.com) (Spark plan — percuma).
2. Enable **Firestore Database** (mode production).
3. Set **Firestore Rules** (deny semua akses client, sebab kita cuma guna Admin SDK dari server):

   ```
   rules_version = '2';
   service cloud.firestore {
     match /databases/{database}/documents {
       match /{document=**} {
         allow read, write: if false;
       }
     }
   }
   ```

4. **Project Settings (gear icon) > Service Accounts > Generate new private key** — download fail JSON.
5. Dari fail JSON tu, salin `project_id`, `client_email`, `private_key` ke `.env.local` (lihat bahagian Firebase dalam `.env.example`).

## Jalankan

```bash
npm install
npm run dev
```

Buka http://localhost:3000/firebase-demo

## Tengok data

Firebase Console > Firestore Database > koleksi `leads` — setiap
pendaftaran akan muncul sebagai satu document.

## Struktur data

```
leads (collection)
  └── {auto-id} (document)
        parentName: string
        parentPhone: string
        parentEmail: string | null
        childName: string
        childAge: number | null
        branch: string
        preferredProgram: string | null
        notes: string | null
        status: "new"
        createdAt: Timestamp
```

Bandingkan dengan Supabase: tak ada `CREATE TABLE`/schema rigid, dan tak
ada JOIN — sebab itu Firestore rasa "lebih senang" start, tapi kurang
sesuai bila data dah banyak relationship (contoh: student perlu link ke
branch, class, fee dalam sistem Minda Optima sebenar).
