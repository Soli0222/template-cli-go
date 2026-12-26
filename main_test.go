package main

import (
	"bytes"
	"strings"
	"testing"
)

func TestCommands(t *testing.T) {
	var out bytes.Buffer
	if err := run([]string{"version"}, &out); err != nil || out.String() != "dev\n" {
		t.Fatalf("version: output=%q error=%v", out.String(), err)
	}
	out.Reset()
	if err := run(nil, &out); err != nil || !strings.Contains(out.String(), "Usage:") {
		t.Fatalf("help: output=%q error=%v", out.String(), err)
	}
	if err := run([]string{"missing"}, &out); err == nil {
		t.Fatal("expected an unknown-command error")
	}
}
