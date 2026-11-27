"use client";

import { Suspense } from "react";
import { SkillHub } from "@/components/SkillHub";
import { PageSkeleton } from "@/components/ui/PageHeader";

export default function ReadingPage() {
  return (
    <Suspense fallback={<PageSkeleton />}>
      <SkillHub skill="reading" />
    </Suspense>
  );
}
