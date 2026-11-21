/** Presentation request lifetime. No analysis rules belong here. */
export class RequestGate {
  private generation = 0;
  private controller: AbortController | undefined;
  cancel() { this.generation++; this.controller?.abort(); }
  begin() {
    this.cancel();
    const generation = this.generation;
    const controller = this.controller = new AbortController();
    return { signal: controller.signal, current: () => generation === this.generation };
  }
}
