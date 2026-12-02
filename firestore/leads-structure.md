# Firestore: koleksi `leads`

Firestore tak ada "schema" rigid macam SQL (tak perlu `CREATE TABLE`), tapi
ini struktur document yang ditulis oleh `src/app/api/register/route.ts`:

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
        utmSource: string | null
        utmMedium: string | null
        utmCampaign: string | null
        utmContent: string | null
        utmTerm: string | null
        fbclid: string | null
        gclid: string | null
        landingUrl: string | null
        eventId: string          // untuk dedupe dengan Meta Pixel / gtag browser-side
        status: "new"            // tukar manual: "contacted" | "enrolled" | "rejected"
        metaCapiStatus: "sent" | "failed"
        ga4Status: "sent" | "failed"
        createdAt: Timestamp
```

## Firestore Security Rules

Rules ni penting — tanpa dia, sesiapa boleh baca/tulis terus dari browser
guna client SDK. Projek ni cuma guna **Admin SDK** (service account) dari
server (API route), jadi client-side tak perlu akses Firestore terus:

```
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /{document=**} {
      allow read, write: if false; // semua akses kena lalu server (Admin SDK)
    }
  }
}
```

Set rules ni dalam Firebase Console > Firestore Database > Rules.

## Cara tengok data

Firebase Console > Firestore Database > koleksi `leads` — setiap
pendaftaran akan muncul sebagai satu document, boleh tengok terus tanpa
query SQL.
