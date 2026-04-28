import { Html, Head, Main, NextScript } from 'next/document'

export default function Document() {
  return (
    <Html lang="he" dir="rtl">
      <Head>
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <meta name="description" content="AliExpress Smart Shopping - AI-powered product reviews, price tracking, and kosher tech curation" />
        <link rel="icon" href="/favicon.ico" />
        <title>Ali Smart Finder - קניות חכמות באליאקספרס</title>
      </Head>
      <body>
        <Main />
        <NextScript />
      </body>
    </Html>
  )
}
