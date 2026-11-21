import type { Metadata } from "next";
import "@xyflow/react/dist/style.css";
import "./globals.css";
export const metadata:Metadata={title:"FlowTrace AI | Investigation workspace",description:"Local evidence-driven API investigation workspace."};
export default function Layout({children}:{children:React.ReactNode}) { return <html lang="en"><body>{children}</body></html>; }
