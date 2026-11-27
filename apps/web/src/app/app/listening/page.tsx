"use client";

import { Suspense } from "react";
import { SkillHub } from "@/components/SkillHub";
import { PageSkeleton } from "@/components/ui/PageHeader";

export default function ListeningPage() {
  return (
    <Suspense fallback={<PageSkeleton />}>
      <SkillHub skill="listening" />
    </Suspense>
  );
}
