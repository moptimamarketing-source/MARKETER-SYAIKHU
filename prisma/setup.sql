-- Run this once in the Supabase SQL Editor (or any Postgres client) to
-- create the tables this app needs. Safe to share a database with other
-- projects — every table is prefixed linkhub_ so nothing else collides.
--
-- Regenerate with: npx prisma migrate diff --from-empty \
--   --to-schema-datamodel prisma/schema.prisma --script

-- CreateTable
CREATE TABLE "linkhub_link" (
    "id" TEXT NOT NULL,
    "slug" TEXT NOT NULL,
    "title" TEXT NOT NULL,
    "url" TEXT NOT NULL,
    "icon" TEXT,
    "order" INTEGER NOT NULL DEFAULT 0,
    "active" BOOLEAN NOT NULL DEFAULT true,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL,

    CONSTRAINT "linkhub_link_pkey" PRIMARY KEY ("id")
);

-- CreateTable
CREATE TABLE "linkhub_click" (
    "id" TEXT NOT NULL,
    "linkId" TEXT NOT NULL,
    "referrer" TEXT,
    "userAgent" TEXT,
    "ipHash" TEXT,
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT "linkhub_click_pkey" PRIMARY KEY ("id")
);

-- CreateIndex
CREATE UNIQUE INDEX "linkhub_link_slug_key" ON "linkhub_link"("slug");

-- CreateIndex
CREATE INDEX "linkhub_click_linkId_idx" ON "linkhub_click"("linkId");

-- CreateIndex
CREATE INDEX "linkhub_click_createdAt_idx" ON "linkhub_click"("createdAt");

-- AddForeignKey
ALTER TABLE "linkhub_click" ADD CONSTRAINT "linkhub_click_linkId_fkey" FOREIGN KEY ("linkId") REFERENCES "linkhub_link"("id") ON DELETE CASCADE ON UPDATE CASCADE;
