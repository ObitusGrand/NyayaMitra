import { create } from "zustand";

export type CaseFile = {
  caseId: string;
  employerName: string;
  activeNotices: string[];
};

type CaseStoreState = {
  caseFile: CaseFile;
  setCaseId: (caseId: string) => void;
  setEmployerName: (employerName: string) => void;
  setActiveNotices: (activeNotices: string[]) => void;
  addActiveNotice: (notice: string) => void;
  resetCaseFile: () => void;
};

const initialCaseFile: CaseFile = {
  caseId: "",
  employerName: "",
  activeNotices: [],
};

export const useCaseStore = create<CaseStoreState>((set) => ({
  caseFile: initialCaseFile,
  setCaseId: (caseId: string) =>
    set((state: CaseStoreState) => ({ caseFile: { ...state.caseFile, caseId } })),
  setEmployerName: (employerName: string) =>
    set((state: CaseStoreState) => ({ caseFile: { ...state.caseFile, employerName } })),
  setActiveNotices: (activeNotices: string[]) =>
    set((state: CaseStoreState) => ({ caseFile: { ...state.caseFile, activeNotices } })),
  addActiveNotice: (notice: string) =>
    set((state: CaseStoreState) => ({
      caseFile: {
        ...state.caseFile,
        activeNotices: [...state.caseFile.activeNotices, notice],
      },
    })),
  resetCaseFile: () => set({ caseFile: initialCaseFile }),
}));
